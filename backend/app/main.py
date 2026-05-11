from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import get_settings
from app.routes import router as tickets_router
from app.middleware import ErrorHandlingMiddleware, RequestLoggingMiddleware
from app.utils.logger import app_logger


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application.
    """
    settings = get_settings()
    
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="GitHub Ticket Automation System API",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json"
    )
    
    # Add middleware
    app.add_middleware(RequestLoggingMiddleware)
    app.add_middleware(ErrorHandlingMiddleware)
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routes
    app.include_router(tickets_router)
    
    # Startup event
    @app.on_event("startup")
    async def startup_event():
        app_logger.info(f"{settings.APP_NAME} v{settings.APP_VERSION} started")
        app_logger.info(f"Debug mode: {settings.DEBUG}")
        app_logger.info(f"GitHub Organization: {settings.GITHUB_OWNER}")
        app_logger.info(f"GitHub Repository: {settings.GITHUB_REPO}")
    
    # Shutdown event
    @app.on_event("shutdown")
    async def shutdown_event():
        app_logger.info("Application shutting down")
    
    return app


# Create app instance
app = create_app()


if __name__ == "__main__":
    import uvicorn
    from app.config.settings import get_settings
    
    settings = get_settings()
    
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level="info"
    )
