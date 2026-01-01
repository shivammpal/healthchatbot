from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# For now, we use a simple file-based database. 
# Later, you can change this URL to a PostgreSQL server.
SQLALCHEMY_DATABASE_URL = "sqlite:///./mental_health.db"

# connect_args is needed only for SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to get the database session in API endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()