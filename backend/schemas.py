from pydantic import BaseModel, Field
from typing import Optional, Dict, List
from datetime import datetime

class UserCreateRequest(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)

class UserResponse(BaseModel):
    id: int
    username: str
    created_at: datetime

class PracticeRequest(BaseModel):
    user_id: int

class EvaluationRequest(BaseModel):
    user_id: int
    chinese_sentence: str
    user_english: str

class ErrorInfo(BaseModel):
    type: str
    description: str

class EvaluationResponse(BaseModel):
    total_score: int
    scores: Dict[str, int]
    errors: List[ErrorInfo]
    suggestions: List[str]
    better_english: str

class PracticeResponse(BaseModel):
    id: int
    user_id: int
    chinese_sentence: str
    user_english: str
    better_english: Optional[str]
    total_score: int
    created_at: datetime

class ErrorTrendItem(BaseModel):
    error_type: str
    count: int
    percentage: float

class ScoreTrendItem(BaseModel):
    date: str
    average_score: float

class StatisticsResponse(BaseModel):
    total_practices: int
    error_trends: List[ErrorTrendItem]
    score_trends: List[ScoreTrendItem]
    average_score: float
