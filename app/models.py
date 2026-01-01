from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class ChatSession(Base):
    __tablename__ = "sessions"

    id = Column(String, primary_key=True, index=True) # UUID string
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to logs
    logs = relationship("AuditLog", back_populates="session")

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String, ForeignKey("sessions.id"))
    
    sender = Column(String) # "user" or "bot"
    message = Column(Text)  # The actual text content
    is_crisis = Column(Boolean, default=False) # Flag if crisis was detected
    timestamp = Column(DateTime, default=datetime.utcnow)

    session = relationship("ChatSession", back_populates="logs")