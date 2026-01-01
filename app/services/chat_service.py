from sqlalchemy.orm import Session
from app.services.rag_service import query_engine
from app.core.security import crisis_detector
from llama_index.core.llms import ChatMessage, MessageRole
from llama_index.llms.gemini import Gemini
from app.core.config import settings
from app.models import ChatSession, AuditLog # Import our DB models
import uuid

# Initialize Chat Model
chat_model = Gemini(
    model_name="models/gemini-2.5-flash", 
    api_key=settings.GOOGLE_API_KEY
)

# In-memory history (for short-term conversation flow)
chat_history_store = {}

async def process_chat(session_id: str, user_message: str, db: Session):
    """
    Main chat logic that now saves to the database.
    """
    # --- DATABASE: Create Session if not exists ---
    # Check if this session_id already exists in the DB
    db_session = db.query(ChatSession).filter(ChatSession.id == session_id).first()
    if not db_session:
        # Create new session record
        db_session = ChatSession(id=session_id)
        db.add(db_session)
        db.commit()

    # --- 1. SAFETY FIRST ---
    if crisis_detector.is_crisis(user_message):
        # Log the crisis message
        log_entry = AuditLog(
            session_id=session_id, 
            sender="user", 
            message=user_message, 
            is_crisis=True
        )
        db.add(log_entry)
        db.commit()
        
        return {
            "response": crisis_detector.CRISIS_RESPONSE,
            "source": "safety_layer"
        }

    # --- DATABASE: Log User Message ---
    user_log = AuditLog(
        session_id=session_id, 
        sender="user", 
        message=user_message, 
        is_crisis=False
    )
    db.add(user_log)
    db.commit()

    # --- 2. RETRIEVE KNOWLEDGE (RAG) ---
    rag_response = query_engine.query(user_message)
    context_str = rag_response.response

    # --- 3. MANAGE HISTORY (In-Memory for LLM context) ---
    if session_id not in chat_history_store:
        chat_history_store[session_id] = [
            ChatMessage(role=MessageRole.SYSTEM, content="You are a compassionate mental health assistant. Use the provided context to answer, but keep a warm, empathetic tone.")
        ]
    
    history = chat_history_store[session_id]
    history.append(ChatMessage(role=MessageRole.USER, content=user_message))
    
    augmented_message = f"Context from trusted documents: {context_str}\n\nUser Question: {user_message}"
    
    # --- 4. GENERATE RESPONSE ---
    temp_history = history[:-1] + [ChatMessage(role=MessageRole.USER, content=augmented_message)]
    response = chat_model.chat(temp_history)
    bot_reply = response.message.content

    # --- 5. UPDATE HISTORY & DB ---
    history.append(ChatMessage(role=MessageRole.ASSISTANT, content=bot_reply))

    # Log Bot Response to DB
    bot_log = AuditLog(
        session_id=session_id, 
        sender="bot", 
        message=bot_reply, 
        is_crisis=False
    )
    db.add(bot_log)
    db.commit()

    return {
        "response": bot_reply,
        "source": "ai_generated"
    }