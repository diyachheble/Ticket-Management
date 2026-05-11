from datetime import datetime
from typing import Any, Dict, List, Optional
import hashlib
import json


def generate_file_hash(file_content: bytes) -> str:
    """Generate SHA256 hash of file content."""
    return hashlib.sha256(file_content).hexdigest()


def sanitize_string(value: str) -> str:
    """Sanitize string input."""
    if not isinstance(value, str):
        return str(value)
    return value.strip()


def parse_labels(labels: str) -> List[str]:
    """Parse comma-separated labels."""
    if not labels:
        return []
    return [label.strip() for label in str(labels).split(",") if label.strip()]


def parse_assignees(assignees: str) -> List[str]:
    """Parse comma-separated assignees."""
    if not assignees:
        return []
    return [assignee.strip() for assignee in str(assignees).split(",") if assignee.strip()]


def format_timestamp() -> str:
    """Get formatted current timestamp."""
    return datetime.now().isoformat()


def is_valid_email(email: str) -> bool:
    """Validate email format."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def dict_to_json(data: Dict) -> str:
    """Convert dictionary to pretty JSON string."""
    return json.dumps(data, indent=2, default=str)


def safe_get_nested(data: Dict, keys: List[str], default: Any = None) -> Any:
    """Safely get nested dictionary value."""
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key, {})
        else:
            return default
    return data if data else default


def chunk_list(items: List, chunk_size: int) -> List[List]:
    """Split list into chunks of specified size."""
    return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]


def retry_with_backoff(func, max_retries: int = 3, backoff_factor: float = 2.0):
    """
    Decorator for retrying a function with exponential backoff.
    """
    async def async_wrapper(*args, **kwargs):
        import asyncio
        for attempt in range(max_retries):
            try:
                return await func(*args, **kwargs)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                wait_time = backoff_factor ** attempt
                await asyncio.sleep(wait_time)
    
    def sync_wrapper(*args, **kwargs):
        import time
        for attempt in range(max_retries):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise
                wait_time = backoff_factor ** attempt
                time.sleep(wait_time)
    
    return async_wrapper if hasattr(func, '__await__') else sync_wrapper


class APIResponse:
    """Standard API response wrapper."""
    
    @staticmethod
    def success(data: Any, message: str = "Success", status_code: int = 200) -> Dict:
        """Create success response."""
        return {
            "success": True,
            "status_code": status_code,
            "message": message,
            "data": data,
            "timestamp": format_timestamp()
        }
    
    @staticmethod
    def error(message: str, error_code: str = "ERROR", status_code: int = 400, details: Optional[Dict] = None) -> Dict:
        """Create error response."""
        return {
            "success": False,
            "status_code": status_code,
            "error_code": error_code,
            "message": message,
            "details": details or {},
            "timestamp": format_timestamp()
        }
