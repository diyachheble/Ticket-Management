import asyncio
import time
from typing import List, Annotated
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.ticket_model import (
    TicketRow,
    CreateTicketsRequest,
    CreateTicketsResponse,
    TicketCreationResult,
    GitHubProjectField
)
from app.services.github_service import GitHubService
from app.services.excel_service import ExcelService
from app.services.project_service import ProjectService
from app.utils.logger import app_logger, github_logger
from app.utils.helpers import APIResponse
from pathlib import Path
from app.config.settings import get_settings
from datetime import datetime

router = APIRouter(prefix="/api", tags=["tickets"])

# Initialize services
github_service = GitHubService()
excel_service = ExcelService()
project_service = ProjectService()


@router.post("/upload")
async def upload_excel(file: Annotated[UploadFile, File(...)]):
    """
    Upload and parse Excel file.
    
    Returns:
        Parsed ticket data from Excel
    """
    try:
        settings = get_settings()
        
        # Validate file type
        if not file.filename.lower().endswith(('.xlsx', '.xls')):
            return APIResponse.error(
                "Invalid file type. Only .xlsx and .xls files are supported.",
                "INVALID_FILE_TYPE",
                status_code=400
            )
        
        # Create uploads directory if not exists
        Path(settings.UPLOAD_DIRECTORY).mkdir(exist_ok=True)
        
        # Save file
        file_path = Path(settings.UPLOAD_DIRECTORY) / file.filename
        content = await file.read()
        
        await asyncio.to_thread(file_path.write_bytes, content)
        
        app_logger.info(f"File uploaded: {file.filename}")
        
        # Validate Excel file
        if not excel_service.validate_excel_file(str(file_path)):
            return APIResponse.error(
                "Invalid Excel file",
                "INVALID_EXCEL",
                status_code=400
            )
        
        # Parse Excel file
        tickets, errors = excel_service.parse_excel_file(str(file_path))
        
        if errors and not tickets:
            return APIResponse.error(
                "Failed to parse Excel file",
                "PARSE_ERROR",
                status_code=400,
                details={"errors": errors}
            )
        
        # Validate tickets
        valid_tickets, validation_errors = excel_service.validate_tickets(tickets)
        
        return APIResponse.success(
            data={
                "tickets": [ticket.model_dump() for ticket in valid_tickets],
                "total": len(valid_tickets),
                "errors": errors + validation_errors,
                "file_path": str(file_path)
            },
            message=f"Successfully parsed {len(valid_tickets)} tickets"
        )
    
    except Exception as e:
        app_logger.error(f"Upload error: {str(e)}")
        return APIResponse.error(
            f"Upload failed: {str(e)}",
            "UPLOAD_ERROR",
            status_code=500
        )


@router.post("/create-tickets")
async def create_tickets(request: CreateTicketsRequest):
    """
    Create GitHub tickets from parsed rows.
    
    Returns:
        Creation results with success/failure information
    """
    try:
        start_time = time.time()
        
        if not request.tickets:
            return APIResponse.error(
                "No tickets provided",
                "NO_TICKETS",
                status_code=400
            )
        
        app_logger.info(f"Starting to create {len(request.tickets)} tickets")
        
        if request.dry_run:
            app_logger.info("DRY RUN MODE: No actual tickets will be created")
        
        # Create tickets concurrently
        results = await _create_tickets_concurrent(request.tickets, request.dry_run)
        
        # Calculate statistics
        successful = sum(1 for r in results if r.success)
        failed = len(results) - successful
        processing_time = time.time() - start_time
        
        app_logger.info(
            f"Ticket creation completed. Success: {successful}, Failed: {failed}, Time: {processing_time:.2f}s"
        )
        
        response = CreateTicketsResponse(
            total=len(results),
            successful=successful,
            failed=failed,
            results=results,
            processing_time_seconds=processing_time
        )
        
        return APIResponse.success(
            data=response.model_dump(),
            message="Ticket creation completed"
        )
    
    except Exception as e:
        app_logger.error(f"Create tickets error: {str(e)}")
        return APIResponse.error(
            f"Ticket creation failed: {str(e)}",
            "CREATION_ERROR",
            status_code=500
        )


async def _create_tickets_concurrent(tickets: List[TicketRow], dry_run: bool = False) -> List[TicketCreationResult]:
    """
    Create tickets concurrently with semaphore for rate limiting.
    """
    settings = get_settings()
    semaphore = asyncio.Semaphore(settings.MAX_CONCURRENT_REQUESTS)
    
    async def create_single_ticket(ticket: TicketRow) -> TicketCreationResult:
        async with semaphore:
            return await _create_single_ticket(ticket, dry_run)
    
    results = await asyncio.gather(
        *[create_single_ticket(ticket) for ticket in tickets],
        return_exceptions=False
    )
    
    return results


async def _create_single_ticket(ticket: TicketRow, dry_run: bool = False) -> TicketCreationResult:
    """
    Create a single ticket with all associated operations.
    """
    try:
        created_at = datetime.now().isoformat()
        
        if dry_run:
            settings = get_settings()
            app_logger.info(f"DRY RUN: Would create ticket '{ticket.title}'")
            return TicketCreationResult(
                ticket=ticket,
                success=True,
                issue_number=999,
                issue_url=f"https://github.com/{settings.GITHUB_OWNER}/{settings.GITHUB_REPO}/issues/999",
                created_at=created_at
            )
        
        # Parse assignees and labels
        assignees = [a.strip() for a in ticket.assignee.split(",") if ticket.assignee]
        labels = [l.strip() for l in ticket.labels.split(",") if ticket.labels]
        
        # Create GitHub issue
        issue_data, issue_error = await github_service.create_issue_async(
            title=ticket.title,
            body=ticket.description,
            assignees=assignees if assignees else None,
            labels=labels if labels else None
        )
        
        if not issue_data:
            error_message = issue_error or "Failed to create GitHub issue"
            return TicketCreationResult(
                ticket=ticket,
                success=False,
                error_message=error_message,
                created_at=created_at
            )
        
        issue_number = issue_data.get("number")
        issue_id = issue_data.get("node_id")
        issue_url = issue_data.get("html_url")
        
        # Add issue to project
        if not await project_service.add_issue_to_project_async(issue_id):
            app_logger.warning(f"Failed to add issue #{issue_number} to project")
        
        # Update project fields
        _update_project_fields(ticket)
        
        github_logger.info(f"Successfully created ticket: {issue_number} - {ticket.title}")
        
        return TicketCreationResult(
            ticket=ticket,
            success=True,
            issue_number=issue_number,
            issue_url=issue_url,
            created_at=created_at
        )
    
    except Exception as e:
        github_logger.error(f"Error creating ticket '{ticket.title}': {str(e)}")
        return TicketCreationResult(
            ticket=ticket,
            success=False,
            error_message=str(e),
            created_at=datetime.now().isoformat()
        )


def _update_project_fields(ticket: TicketRow) -> None:
    """
    Update project fields for a created issue.
    """
    settings = get_settings()
    
    try:
        # Get project item ID
        # Note: This requires fetching the item from the project
        # For now, we'll attempt to update fields if they are provided
        
        updates = []
        
        if ticket.sprint:
            updates.append((settings.GITHUB_SPRINT_FIELD_ID, ticket.sprint))
        
        if ticket.status:
            updates.append((settings.GITHUB_STATUS_FIELD_ID, ticket.status))
        
        if ticket.priority:
            updates.append((settings.GITHUB_PRIORITY_FIELD_ID, ticket.priority))
        
        if ticket.story_points:
            updates.append((settings.GITHUB_STORY_POINTS_FIELD_ID, str(ticket.story_points)))
        
        for field_id, value in updates:
            # Note: This is a simplified approach. In production, you would need
            # to fetch the project item ID first
            app_logger.debug(f"Would update field {field_id} with value {value}")
    
    except Exception as e:
        app_logger.error(f"Error updating project fields: {str(e)}")


@router.get("/project-fields")
async def get_project_fields():
    """
    Get GitHub project fields and their options.
    """
    try:
        fields = project_service.get_project_fields()
        
        if not fields:
            return APIResponse.error(
                "Failed to fetch project fields",
                "FETCH_ERROR",
                status_code=500
            )
        
        return APIResponse.success(
            data={"fields": fields},
            message=f"Retrieved {len(fields)} project fields"
        )
    
    except Exception as e:
        app_logger.error(f"Get project fields error: {str(e)}")
        return APIResponse.error(
            f"Failed to fetch project fields: {str(e)}",
            "FETCH_ERROR",
            status_code=500
        )


@router.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return APIResponse.success(
        data={"status": "healthy"},
        message="Server is running"
    )
