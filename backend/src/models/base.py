from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import os

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./robotics_book.db")  # Temporary for now
engine = create_engine(DATABASE_URL)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login_at = Column(DateTime, nullable=True)
    is_verified = Column(Boolean, default=False)

    # Relationship to user profiles
    profile = relationship("UserProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")

class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    background = Column(String, nullable=False, default="none")  # software, hardware, hybrid, none
    experience_level = Column(String, nullable=False, default="beginner")  # beginner, intermediate, advanced
    preferred_language = Column(String, nullable=False, default="en")
    interests = Column(String, nullable=True)  # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship
    user = relationship("User", back_populates="profile")

class ChapterContent(Base):
    __tablename__ = "chapter_contents"

    id = Column(Integer, primary_key=True, index=True)
    module_id = Column(String, nullable=False)
    chapter_number = Column(Integer, nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    urdu_content = Column(Text, nullable=True)
    embedding_id = Column(String, nullable=True)  # Reference to Qdrant vector ID
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        # Ensure unique chapter numbers per module
        # This would require a unique constraint, but we'll handle this in business logic for now
    )

class PersonalizedContent(Base):
    __tablename__ = "personalized_contents"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content_id = Column(String, nullable=False)  # Reference to chapter content
    personalized_text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship
    user = relationship("User")

class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(Integer, ForeignKey("chapter_contents.id"), nullable=False)
    question = Column(Text, nullable=False)
    options = Column(String, nullable=False)  # JSON string
    correct_answer = Column(String, nullable=False)
    explanation = Column(Text, nullable=True)
    difficulty = Column(String, nullable=False, default="medium")  # easy, medium, hard
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship
    content = relationship("ChapterContent")

class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    module_id = Column(String, nullable=False)
    chapter_number = Column(Integer, nullable=False)
    completed_at = Column(DateTime, nullable=True)
    quiz_score = Column(Integer, nullable=True)  # 0-100
    time_spent_seconds = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship
    user = relationship("User")

class VectorEmbedding(Base):
    __tablename__ = "vector_embeddings"

    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(String, nullable=False)
    vector_data = Column(String, nullable=False)  # JSON string representation
    content_type = Column(String, nullable=False, default="chapter")  # chapter, section, code_block
    metadata = Column(String, nullable=True)  # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)

class RAGSession(Base):
    __tablename__ = "rag_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)  # Nullable for anonymous sessions
    query = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    sources = Column(String, nullable=False)  # JSON string of sources
    created_at = Column(DateTime, default=datetime.utcnow)
    tokens_used = Column(Integer, default=0)

    # Relationship
    user = relationship("User")

# Additional models for simulation examples
class SimulationExample(Base):
    __tablename__ = "simulation_examples"

    id = Column(Integer, primary_key=True, index=True)
    module_id = Column(String, nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    file_path = Column(String, nullable=False)  # Path to the simulation file
    language = Column(String, nullable=False)  # python, c++, etc.
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ExampleResult(Base):
    __tablename__ = "example_results"

    id = Column(Integer, primary_key=True, index=True)
    example_id = Column(Integer, ForeignKey("simulation_examples.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    result = Column(Text, nullable=True)  # Output or result of the example
    success = Column(Boolean, nullable=False, default=False)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    example = relationship("SimulationExample")
    user = relationship("User")