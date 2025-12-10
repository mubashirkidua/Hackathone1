from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

# Create router
router = APIRouter()

# Pydantic models
class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    selected_text: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    sources: List[dict]
    session_id: str
    tokens_used: int

class Source(BaseModel):
    content_id: str
    title: str
    url: str
    snippet: str
    score: float

class RetrievalRequest(BaseModel):
    query: str
    top_k: int = 5
    selected_text: Optional[str] = None

class RetrievalResult(BaseModel):
    content_id: str
    title: str
    content: str
    source_url: str
    score: float

# Mock storage for sessions
mock_sessions = []

@router.post("/chat", response_model=ChatResponse)
async def chat_with_rag(chat_request: ChatRequest):
    """
    Chat with the RAG bot
    """
    session_id = chat_request.session_id or str(uuid.uuid4())
    
    # Store or update session
    session_exists = False
    for session in mock_sessions:
        if session["session_id"] == session_id:
            session_exists = True
            break
    
    if not session_exists:
        mock_sessions.append({
            "session_id": session_id,
            "created_at": datetime.utcnow(),
            "messages": []
        })
    
    # Mock response - in real implementation this would connect to RAG
    mock_response = f"Thank you for your question about '{chat_request.message[:20]}...'. Based on the book content, this topic covers fundamental concepts in robotics and AI."
    
    # Mock sources - in real implementation this would come from Qdrant
    sources = [
        {
            "content_id": "module-1/chapter-1",
            "title": "Foundations of ROS 2 for Humanoid Robotics",
            "url": "/docs/module-1/ros2-foundations",
            "snippet": "This chapter introduces the basics of ROS 2 for humanoid robotics...",
            "score": 0.95
        },
        {
            "content_id": "module-1/chapter-2",
            "title": "Bridging Python Agents with ROS 2 (rclpy)",
            "url": "/docs/module-1/rclpy-integration",
            "snippet": "This chapter explains how to connect Python-based agents with ROS 2...",
            "score": 0.87
        }
    ]
    
    return ChatResponse(
        response=mock_response,
        sources=sources,
        session_id=session_id,
        tokens_used=42
    )

@router.post("/retrieve")
async def retrieve_content(retrieval_request: RetrievalRequest):
    """
    Retrieve relevant content from the book
    """
    # Mock implementation - in real implementation this would query Qdrant
    results = [
        RetrievalResult(
            content_id="module-1/chapter-1",
            title="Foundations of ROS 2 for Humanoid Robotics",
            content="# Foundations of ROS 2 for Humanoid Robotics\n\nThis chapter introduces the basics of ROS 2 for humanoid robotics...",
            source_url="/docs/module-1/ros2-foundations",
            score=0.95
        ),
        RetrievalResult(
            content_id="module-1/chapter-2",
            title="Bridging Python Agents with ROS 2 (rclpy)",
            content="# Bridging Python Agents with ROS 2\n\nThis chapter explains how to connect Python-based agents with ROS 2...",
            source_url="/docs/module-1/rclpy-integration",
            score=0.87
        )
    ]
    
    return {
        "results": results[:retrieval_request.top_k],
        "query": retrieval_request.query
    }