"""
Doctor Consultation Token Management System
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from .models.doctor import DoctorStatus
from .models.token_system import TokenSystem
from .models.consultation_stats import ConsultationStats
from .routes import api_routes

def create_app():
    """Create and configure FastAPI application"""
    app = FastAPI(
        title="Doctor Consultation Token System",
        description="A system to manage doctor consultation tokens and queue",
        version="1.0.0"
    )
    
    # Mount static files
    app.mount("/static", StaticFiles(directory="static"), name="static")
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include API routes
    app.include_router(api_routes.router, prefix="/api")
    
    @app.get("/")
    def read_root():
        return RedirectResponse(url="/static/index.html")
    
    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
