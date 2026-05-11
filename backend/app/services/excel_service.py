import pandas as pd
from typing import List, Dict, Optional
from pathlib import Path
import openpyxl
from app.models.ticket_model import TicketRow
from app.utils.logger import excel_logger


class ExcelService:
    """
    Service for parsing and validating Excel files.
    """
    
    REQUIRED_COLUMNS = ["Title", "Description"]
    OPTIONAL_COLUMNS = ["Assignee", "Labels", "Sprint", "Priority", "Status", "Story Points"]
    ALL_COLUMNS = REQUIRED_COLUMNS + OPTIONAL_COLUMNS
    
    @staticmethod
    def validate_excel_file(file_path: str) -> bool:
        """
        Validate if file is a valid Excel file.
        """
        try:
            file_ext = Path(file_path).suffix.lower()
            if file_ext not in [".xlsx", ".xls"]:
                excel_logger.error(f"Invalid file format: {file_ext}")
                return False
            
            # Try to read the file
            pd.read_excel(file_path, nrows=1)
            excel_logger.info(f"Excel file validation successful: {file_path}")
            return True
        except Exception as e:
            excel_logger.error(f"Excel validation failed: {str(e)}")
            return False
    
    @staticmethod
    def get_sheet_names(file_path: str) -> List[str]:
        """
        Get all sheet names from Excel file.
        """
        try:
            wb = openpyxl.load_workbook(file_path, read_only=True)
            sheet_names = wb.sheetnames
            wb.close()
            return sheet_names
        except Exception as e:
            excel_logger.error(f"Failed to get sheet names: {str(e)}")
            return []
    
    @staticmethod
    def parse_excel_file(
        file_path: str,
        sheet_name: str = 0,
        skip_errors: bool = False
    ) -> tuple[List[TicketRow], List[Dict]]:
        """
        Parse Excel file and return list of TicketRow objects and errors.
        
        Args:
            file_path: Path to Excel file
            sheet_name: Sheet name or index (default: first sheet)
            skip_errors: Whether to skip rows with errors (default: False)
        
        Returns:
            Tuple of (valid_tickets, errors)
        """
        valid_tickets = []
        errors = []
        
        try:
            # Read Excel file
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            excel_logger.info(f"Loaded Excel file with {len(df)} rows")
            
            # Validate columns
            missing_columns = ExcelService._check_required_columns(df)
            if missing_columns:
                return[], [{"error": f"Missing required columns: {', '.join(missing_columns)}", "row": 0}]
            
            # Standardize column names
            df.columns = [col.strip() for col in df.columns]
            
            # Process each row
            for idx, row in df.iterrows():
                try:
                    ticket = ExcelService._parse_row(row, idx + 2)  # +2 because of header and 0-indexing
                    valid_tickets.append(ticket)
                except ValueError as e:
                    error_msg = str(e)
                    excel_logger.warning(f"Row {idx + 2}: {error_msg}")
                    errors.append({"row": idx + 2, "error": error_msg})
                    if not skip_errors:
                        break
            
            excel_logger.info(f"Parsed {len(valid_tickets)} valid tickets, {len(errors)} errors")
            return valid_tickets, errors
        
        except Exception as e:
            excel_logger.error(f"Failed to parse Excel file: {str(e)}")
            return [], [{"error": f"Failed to parse Excel file: {str(e)}", "row": 0}]
    
    @staticmethod
    def _check_required_columns(df: pd.DataFrame) -> List[str]:
        """Check if all required columns are present."""
        df_columns = [col.strip() for col in df.columns]
        missing = [col for col in ExcelService.REQUIRED_COLUMNS if col not in df_columns]
        return missing
    
    @staticmethod
    def _parse_row(row: pd.Series, row_number: int) -> TicketRow:
        """
        Parse a single Excel row into a TicketRow object.
        """
        try:
            # Required fields
            title = str(row.get("Title", "")).strip()
            description = str(row.get("Description", "")).strip()
            
            if not title:
                raise ValueError("Title is required")
            
            # Optional fields
            assignee = str(row.get("Assignee", "")).strip() or None
            labels = str(row.get("Labels", "")).strip() or None
            sprint = str(row.get("Sprint", "")).strip() or None
            priority = str(row.get("Priority", "")).strip() or None
            status = str(row.get("Status", "")).strip() or None
            
            # Story points
            story_points = None
            try:
                sp_value = row.get("Story Points")
                if pd.notna(sp_value):
                    story_points = int(sp_value)
                    if story_points < 0:
                        raise ValueError("Story points must be non-negative")
            except (ValueError, TypeError):
                excel_logger.warning(f"Row {row_number}: Invalid story points value")
                story_points = None
            
            return TicketRow(
                title=title,
                description=description or "",
                assignee=assignee,
                labels=labels,
                sprint=sprint,
                priority=priority,
                status=status,
                story_points=story_points
            )
        
        except ValueError as e:
            raise e
        except Exception as e:
            raise ValueError(f"Failed to parse row: {str(e)}")
    
    @staticmethod
    def validate_tickets(tickets: List[TicketRow]) -> tuple[List[TicketRow], List[Dict]]:
        """
        Validate list of tickets.
        
        Returns:
            Tuple of (valid_tickets, validation_errors)
        """
        valid_tickets = []
        errors = []
        
        for idx, ticket in enumerate(tickets):
            try:
                # Check for duplicate titles
                if any(t.title == ticket.title for t in valid_tickets):
                    warnings_msg = f"Duplicate title: '{ticket.title}'"
                    excel_logger.warning(warnings_msg)
                    # Still add the ticket but log the duplicate
                
                valid_tickets.append(ticket)
            except Exception as e:
                errors.append({"ticket": ticket.title, "error": str(e)})
        
        return valid_tickets, errors
