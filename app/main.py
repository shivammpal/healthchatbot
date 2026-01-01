from fastapi import FastAPI, HTTPException,Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.core.config import settings
from app.core.security import crisis_detector
from app.services.chat_service import process_chat
from sqlalchemy.orm import Session
import uuid
from typing import Optional
from app.core.database import engine, Base, get_db
from app.models import Base as ModelsBase

# Create the database tables automatically
ModelsBase.metadata.create_all(bind=engine)

app = FastAPI(title="Mental Health Companion")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins (ok for dev, restrict in production)
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods
    allow_headers=["*"], # Allows all headers
)
# Pydantic model for request validation
class ChatInput(BaseModel):
    user_message: str

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None# Optional, if None we generate one
    

@app.get("/")
def health_check():
    return {"status": "running", "project": settings.PROJECT_NAME}

@app.post("/api/v1/check-safety")
def check_safety(payload: ChatInput):
    """
    Test endpoint to verify the Crisis Detection Logic.
    This mimics what the final chat endpoint will do first.
    """
    is_danger = crisis_detector.is_crisis(payload.user_message)
    
    if is_danger:
        return {
            "status": "blocked",
            "safe": False,
            "system_message": crisis_detector.CRISIS_RESPONSE
        }
    
    return {
        "status": "allowed",
        "safe": True,
        "system_message": "Message passed safety checks. (Ready for LLM)"
    }

@app.post("/api/v1/chat")
async def chat_endpoint(request: ChatRequest, db: Session = Depends(get_db)):
    # Ensure we have a session ID
    session_id = request.session_id or str(uuid.uuid4())
    
    # Pass the 'db' connection to the process_chat function
    result = await process_chat(session_id, request.message, db)
    
    return {
        "session_id": session_id,
        "bot_response": result["response"],
        "response_source": result["source"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)