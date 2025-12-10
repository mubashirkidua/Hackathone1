#!/bin/bash

# Script to update agent-specific context with new technology information
# Usage: ./update-agent-context.sh [agent-name]

AGENT_NAME=${1:-qwen}

case $AGENT_NAME in
  "qwen")
    echo "Updating context for Qwen agent"
    # For this implementation, we'll create/update a file with new tech information
    cat <<EOF > .specify/memory/qwen-context.md
# Technology Context for Qwen Agent

## New Technologies for AI/Spec-Driven Book + RAG Robotics System:

### Docusaurus
- Static site generator for technical documentation
- Supports Markdown/MDX content
- Plugin ecosystem for search, versioning, etc.
- Deployable to GitHub Pages

### FastAPI
- Modern Python web framework for building APIs
- Automatic API documentation with Swagger/OpenAPI
- Type validation using Pydantic
- High performance with async support

### Qdrant Cloud
- Vector search engine for similarity search
- Cloud-hosted solution for vector embeddings
- Used for RAG (Retrieval Augmented Generation)
- Supports semantic search capabilities

### Better-Auth
- Authentication library for web applications
- Supports multiple authentication providers
- Secure session management
- Integration with various frontend frameworks

### ROS 2 (Robot Operating System 2)
- Middleware for robotics applications
- Humble Hawksbill and Iron Irwini distributions
- Nodes, Topics, Services, and Actions for communication
- URDF for robot description

### Gazebo
- 3D simulation environment for robotics
- Physics engine for realistic simulation
- Integration with ROS 2
- Supports sensor simulation

### NVIDIA Isaac
- Simulation and AI framework for robotics
- Isaac Sim for photorealistic simulation
- Isaac ROS for perception pipelines
- Visual SLAM (VSLAM) capabilities

### OpenAI ChatKit/Agents
- Framework for building conversational AI
- Used for RAG-based chatbot implementation
- Integration with custom knowledge bases
- Source attribution and deterministic responses

### Vector Database Concepts
- Embeddings for semantic search
- RAG (Retrieval Augmented Generation)
- Similarity search algorithms
- Chunking strategies for content retrieval

EOF
    echo "Qwen agent context updated successfully"
    ;;
  *)
    echo "Unknown agent: $AGENT_NAME"
    echo "Supported agents: qwen"
    exit 1
    ;;
esac