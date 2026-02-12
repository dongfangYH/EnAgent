from sqlalchemy import Column, Integer, String, Text, SmallInteger, DateTime, ForeignKey, Enum, UniqueConstraint, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector
from datetime import datetime
import enum
import uuid

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Practice(Base):
    __tablename__ = "practices"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    chinese_sentence = Column(Text, nullable=False)
    user_english = Column(Text, nullable=False)
    better_english = Column(Text)
    total_score = Column(SmallInteger, nullable=False)
    embedding = Column(Vector(1536), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_practices_user_created', 'user_id', 'created_at'),
    )

class ScoreDimension(str, enum.Enum):
    GRAMMAR = "grammar"
    VOCABULARY = "vocabulary"
    ACCURACY = "accuracy"
    FLUENCY = "fluency"
    COMPLETENESS = "completeness"

class Score(Base):
    __tablename__ = "scores"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    practice_id = Column(Integer, ForeignKey("practices.id", ondelete="CASCADE"), nullable=False)
    dimension = Column(Enum(ScoreDimension), nullable=False)
    score = Column(SmallInteger, nullable=False)
    
    __table_args__ = (
        UniqueConstraint('practice_id', 'dimension', name='uq_practice_dimension'),
    )

class Error(Base):
    __tablename__ = "errors"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    practice_id = Column(Integer, ForeignKey("practices.id", ondelete="CASCADE"), nullable=False)
    error_type = Column(String(50), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_errors_practice_type', 'practice_id', 'error_type'),
    )
