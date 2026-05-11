from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from app.utils.logger import app_logger
from app.utils.helpers import APIResponse


class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """
    Middleware for global error handling.
    """
    
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            return response
        except HTTPException as http_exc:
            app_logger.error(f"HTTP error: {http_exc.status_code} - {http_exc.detail}")
            return APIResponse.error(
                http_exc.detail,
                "HTTP_ERROR",
                status_code=http_exc.status_code
            )
        except Exception as exc:
            app_logger.error(f"Unexpected error: {str(exc)}", exc_info=True)
            return APIResponse.error(
                "Internal server error",
                "INTERNAL_ERROR",
                status_code=500
            )


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware for logging requests and responses.
    """
    
    async def dispatch(self, request: Request, call_next):
        app_logger.info(f"{request.method} {request.url.path}")
        
        response = await call_next(request)
        
        app_logger.info(f"{request.method} {request.url.path} - {response.status_code}")
        
        return response
