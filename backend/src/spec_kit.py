"""
Spec-Kit Plus Specifications Framework for AI/Spec-Driven Robotics Book
This file outlines how specifications will be validated and used in the project.
"""

import json
from typing import Dict, Any, List
from dataclasses import dataclass

@dataclass
class Specification:
    """Base class for all specifications in the system"""
    id: str
    title: str
    description: str
    version: str
    created_at: str
    updated_at: str
    content: Dict[str, Any]

class SpecValidator:
    """Validates that content matches specifications"""
    
    @staticmethod
    def validate_chapter_spec(content: str, spec: Specification) -> bool:
        """
        Validate chapter content against a specification
        """
        # Basic validation: check if content has required structure
        required_fields = spec.content.get('required_fields', [])
        
        for field in required_fields:
            if field not in content:
                return False
        
        return True
    
    @staticmethod
    def validate_module_spec(content: Dict[str, Any], spec: Specification) -> bool:
        """
        Validate module content against a specification
        """
        # Check if module has required chapters
        required_chapters = spec.content.get('required_chapters', [])
        available_chapters = content.get('chapters', [])
        
        for chapter in required_chapters:
            if chapter not in [c.get('title', '') for c in available_chapters]:
                return False
        
        return True

class SpecManager:
    """Manages the lifecycle of specifications"""
    
    def __init__(self):
        self.specifications: Dict[str, Specification] = {}
    
    def register_spec(self, spec: Specification):
        """Register a new specification"""
        self.specifications[spec.id] = spec
    
    def get_spec(self, spec_id: str) -> Specification:
        """Get a specification by ID"""
        return self.specifications.get(spec_id)
    
    def validate_content(self, content: Any, spec_id: str, content_type: str) -> bool:
        """Validate content against a specification"""
        spec = self.get_spec(spec_id)
        if not spec:
            raise ValueError(f"Specification {spec_id} not found")
        
        validator = SpecValidator()
        
        if content_type == "chapter":
            return validator.validate_chapter_spec(content, spec)
        elif content_type == "module":
            return validator.validate_module_spec(content, spec)
        else:
            raise ValueError(f"Unknown content type: {content_type}")

# Example usage
def create_ros2_module_spec() -> Specification:
    """Create a sample specification for ROS 2 module"""
    return Specification(
        id="module-1-spec",
        title="ROS 2 Fundamentals Module Specification",
        description="Specification for the ROS 2 fundamentals module",
        version="1.0.0",
        created_at="2025-01-15",
        updated_at="2025-01-15",
        content={
            "required_chapters": [
                "Foundations of ROS 2 for Humanoid Robotics",
                "Bridging Python Agents with ROS 2 (rclpy)",
                "Understanding URDF for Humanoids"
            ],
            "learning_objectives": [
                "Understand ROS 2 communication patterns",
                "Implement rclpy-based agents",
                "Create URDF models for humanoid robots"
            ],
            "technical_requirements": [
                "All code examples must run in simulation",
                "Diagrams must illustrate data flow",
                "All concepts must align with ROS 2 documentation"
            ]
        }
    )

def create_rag_spec() -> Specification:
    """Create a sample specification for RAG functionality"""
    return Specification(
        id="rag-spec",
        title="RAG System Specification",
        description="Specification for the RAG system",
        version="1.0.0",
        created_at="2025-01-15",
        updated_at="2025-01-15",
        content={
            "required_features": [
                "Content retrieval",
                "Source citation",
                "Session management"
            ],
            "performance_requirements": [
                "Response time < 2 seconds",
                "Citation accuracy > 95%"
            ],
            "technical_requirements": [
                "Integration with Qdrant vector store",
                "Support for multiple content types",
                "Deterministic responses from source content"
            ]
        }
    )

# Initialize the manager with standard specs
spec_manager = SpecManager()
spec_manager.register_spec(create_ros2_module_spec())
spec_manager.register_spec(create_rag_spec())