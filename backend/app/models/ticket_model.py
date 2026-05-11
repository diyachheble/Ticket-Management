from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class TicketRow(BaseModel):
    """Model for a single ticket row from Excel."""
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(default="", max_length=2000)
    assignee: Optional[str] = Field(default=None)
    labels: Optional[str] = Field(default=None)
    sprint: Optional[str] = Field(default=None)
    priority: Optional[str] = Field(default=None)
    status: Optional[str] = Field(default=None)
    story_points: Optional[int] = Field(default=None, ge=0)
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "Login Bug",
                "description": "Fix login redirect issue",
                "assignee": "diya",
                "labels": "bug,backend",
                "sprint": "Sprint 12",
                "priority": "High",
                "status": "Todo",
                "story_points": 3
            }
        }


class ExcelParseRequest(BaseModel):
    """Request model for Excel parsing."""
    file_path: str
    skip_errors: bool = False


class CreateTicketsRequest(BaseModel):
    """Request model for creating tickets."""
    tickets: List[TicketRow]
    dry_run: bool = False


class TicketCreationResult(BaseModel):
    """Result of creating a single ticket."""
    ticket: TicketRow
    success: bool
    issue_number: Optional[int] = None
    issue_url: Optional[str] = None
    error_message: Optional[str] = None
    created_at: str


class CreateTicketsResponse(BaseModel):
    """Response model for ticket creation."""
    total: int
    successful: int
    failed: int
    results: List[TicketCreationResult]
    processing_time_seconds: float


class GitHubProjectField(BaseModel):
    """Model for GitHub Project field."""
    field_id: str
    field_name: str
    field_type: str
    options: Optional[List[dict]] = None


class TicketLog(BaseModel):
    """Model for ticket creation log."""
    ticket_id: str
    title: str
    status: str  # "pending", "processing", "success", "failed"
    issue_number: Optional[int] = None
    issue_url: Optional[str] = None
    error_message: Optional[str] = None
    created_at: str
    updated_at: str
    retry_count: int = 0
