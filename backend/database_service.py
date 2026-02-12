from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.sql import func, text
from datetime import datetime, timedelta
from typing import List, Dict, Any
from models import User, Practice, Score, Error, ScoreDimension
from schemas import StatisticsResponse, ErrorTrendItem, ScoreTrendItem
from collections import defaultdict

class DatabaseService:
    def __init__(self, session_factory: sessionmaker):
        self.session_factory = session_factory
    
    def get_user_error_summary(self, user_id: int, limit: int = 5) -> List[Dict[str, Any]]:
        """Get the most common error types for a user"""
        db = self.session_factory()
        try:
            errors = db.query(
                Error.error_type,
                func.count(Error.id).label('count')
            ).join(Practice).filter(
                Practice.user_id == user_id
            ).group_by(
                Error.error_type
            ).order_by(
                func.count(Error.id).desc()
            ).limit(limit).all()
            
            return [{"error_type": e[0], "count": e[1]} for e in errors]
        finally:
            db.close()
    
    def get_user_statistics(self, user_id: int, period: str = "all") -> StatisticsResponse:
        """Get comprehensive statistics for a user"""
        db = self.session_factory()
        try:
            # Filter by period
            if period == "week":
                start_date = datetime.utcnow() - timedelta(days=7)
            elif period == "month":
                start_date = datetime.utcnow() - timedelta(days=30)
            else:
                start_date = datetime.utcnow() - timedelta(days=365*10)  # Very far back
            
            # Total practices
            total_practices = db.query(func.count(Practice.id)).filter(
                Practice.user_id == user_id,
                Practice.created_at >= start_date
            ).scalar() or 0
            
            # Error trends
            error_data = db.query(
                Error.error_type,
                func.count(Error.id).label('count')
            ).join(Practice).filter(
                Practice.user_id == user_id,
                Practice.created_at >= start_date
            ).group_by(
                Error.error_type
            ).all()
            
            total_errors = sum(e[1] for e in error_data) or 1
            error_trends = [
                ErrorTrendItem(
                    error_type=e[0],
                    count=e[1],
                    percentage=round((e[1] / total_errors) * 100, 2)
                )
                for e in error_data
            ]
            
            # Score trends (by date)
            score_data = db.query(
                func.date(Practice.created_at).label('date'),
                func.avg(Practice.total_score).label('avg_score')
            ).filter(
                Practice.user_id == user_id,
                Practice.created_at >= start_date
            ).group_by(
                func.date(Practice.created_at)
            ).order_by(
                func.date(Practice.created_at)
            ).all()
            
            score_trends = [
                ScoreTrendItem(
                    date=str(s[0]),
                    average_score=round(float(s[1]), 2) if s[1] else 0
                )
                for s in score_data
            ]
            
            # Average score
            avg_score = db.query(func.avg(Practice.total_score)).filter(
                Practice.user_id == user_id,
                Practice.created_at >= start_date
            ).scalar() or 0
            avg_score = round(float(avg_score), 2)
            
            return StatisticsResponse(
                total_practices=total_practices,
                error_trends=error_trends,
                score_trends=score_trends,
                average_score=avg_score
            )
        finally:
            db.close()
    
    def get_user_practices(self, user_id: int, limit: int = 20) -> List[Dict[str, Any]]:
        """Get recent practices for a user"""
        db = self.session_factory()
        try:
            practices = db.query(Practice).filter(
                Practice.user_id == user_id
            ).order_by(
                Practice.created_at.desc()
            ).limit(limit).all()
            
            return [
                {
                    "id": p.id,
                    "chinese_sentence": p.chinese_sentence,
                    "user_english": p.user_english,
                    "better_english": p.better_english,
                    "total_score": p.total_score,
                    "created_at": p.created_at
                }
                for p in practices
            ]
        finally:
            db.close()
