from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.sql import text

from models import Base, User, Practice, Score, Error
from schemas import UserCreateRequest, UserResponse, PracticeRequest, EvaluationRequest, PracticeResponse, StatisticsResponse, EvaluationResponse
from agent import SentenceMakingAgent
from database_service import DatabaseService

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/english_agent")
LLM_MODEL = os.getenv("LLM_MODEL", "dashscope/qwen-plus")
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_TEMPERATURE = os.getenv("LLM_TEMPERATURE", "0.7")

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Initializing database...")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Ensure pgvector extension is created
        db.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        db.commit()
    except Exception as e:
        print(f"Note: pgvector extension may already exist: {e}")
        db.rollback()
    finally:
        db.close()
    yield
    # Shutdown
    print("Shutting down...")

app = FastAPI(title="English Learning Agent API", version="1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db_service = DatabaseService(SessionLocal)
litellm_config = {
    "model": LLM_MODEL,
    "api_key": LLM_API_KEY,
    "temperature": LLM_TEMPERATURE
}
agent = SentenceMakingAgent(db_service, litellm_config)

@app.post("/api/users", response_model=UserResponse)
def create_or_get_user(request: UserCreateRequest, db: Session = Depends(get_db)):
    """Create a new user or return existing user"""
    user = db.query(User).filter(User.username == request.username).first()
    
    if not user:
        user = User(username=request.username)
        db.add(user)
        db.commit()
        db.refresh(user)
    
    return UserResponse(id=user.id, username=user.username, created_at=user.created_at)

@app.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return UserResponse(id=user.id, username=user.username, created_at=user.created_at)

@app.post("/api/practice/generate", response_model=dict)
async def generate_sentence(request: PracticeRequest, db: Session = Depends(get_db)):
    """Generate a Chinese sentence for the user to translate"""
    user = db.query(User).filter(User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    sentence = await agent.generate_sentence(user.id)
    return {"chinese_sentence": sentence}

@app.post("/api/practice/evaluate", response_model=EvaluationResponse)
async def evaluate_translation(
    request: EvaluationRequest,
    db: Session = Depends(get_db)
):
    """Evaluate user's English translation"""
    user = db.query(User).filter(User.id == request.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    evaluation = await agent.evaluate_translation(
        request.user_id, request.chinese_sentence, request.user_english
    )
    
    # Store in database
    practice = Practice(
        user_id=request.user_id,
        chinese_sentence=request.chinese_sentence,
        user_english=request.user_english,
        better_english=evaluation["better_english"],
        total_score=evaluation["total_score"],
        embedding=None  # Will be updated with vector later
    )
    db.add(practice)
    db.flush()
    
    # Store dimension scores
    for dimension, score_value in evaluation["scores"].items():
        score = Score(
            practice_id=practice.id,
            dimension=dimension,
            score=score_value
        )
        db.add(score)
    
    # Store errors
    for error_info in evaluation["errors"]:
        error = Error(
            practice_id=practice.id,
            error_type=error_info["type"],
            description=error_info["description"]
        )
        db.add(error)
    
    db.commit()
    
    return EvaluationResponse(
        total_score=evaluation["total_score"],
        scores=evaluation["scores"],
        errors=evaluation["errors"],
        suggestions=evaluation["suggestions"],
        better_english=evaluation["better_english"]
    )

@app.get("/api/statistics/{user_id}", response_model=StatisticsResponse)
def get_statistics(user_id: int, period: str = "all", db: Session = Depends(get_db)):
    """Get user statistics"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    stats = db_service.get_user_statistics(user_id, period)
    return stats

@app.get("/api/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
