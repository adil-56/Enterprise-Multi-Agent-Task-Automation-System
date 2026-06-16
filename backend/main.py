from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.db.database import Base, engine
from backend.api.routes import tasks, documents

# Initialize database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Enterprise Multi-Agent Task Automation System API",
    description="API for managing tasks and documents with LangGraph agents.",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for development
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(documents.router, prefix="/api/documents", tags=["documents"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Multi-Agent Task Automation System API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
