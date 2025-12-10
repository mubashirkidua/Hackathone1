<!-- SYNC IMPACT REPORT
Version change: N/A (new document) → 1.0.0
Modified principles: N/A
Added sections: All principles and sections are new for this initial constitution
Removed sections: N/A
Templates requiring updates: 
- ✅ .specify/templates/plan-template.md - needs alignment with new principles
- ✅ .specify/templates/spec-template.md - needs alignment with new constraints
- ✅ .specify/templates/tasks-template.md - needs alignment with new task types
Templates requiring manual updates: ⚠ None
Follow-up TODOs: None
 -->

# AI/Spec-Driven Book + Integrated RAG Chatbot Constitution

## Core Principles

### Spec-Driven Automation
All book content must be generated, structured, and validated using Spec-Kit Plus specifications and AI workflows. Every chapter, code snippet, and deployment instruction must follow spec-driven development patterns to ensure consistency and maintainability.

### Technical Accuracy
All explanations related to humanoid robotics, ROS 2, Gazebo, Unity, Isaac, VSLAM, Nav2, and VLA must follow canonical documentation and validated robotics literature. Technical content must be fact-checked against official documentation, peer-reviewed papers, and proven implementations before publication.

### Traceable Implementation
All code blocks, architecture diagrams, and deployment steps must be reproducible using the described toolchain. Every code example must be tested in actual environments and include clear execution instructions, dependencies, and expected outcomes for successful replication.

### User-Adaptive Learning
Content must support personalization and Urdu translation for logged-in users based on their background profile. The system must adapt complexity, examples, and focus areas based on user expertise levels, technical background, and linguistic preferences.

### Integrated Intelligence
RAG chatbot must strictly answer from book content or selected text using vector search, embeddings, and retrieval pipelines. The chatbot must not hallucinate or generate responses beyond the scope of the book content, ensuring all answers are traceable to specific book sections.

## Additional Constraints

### Documentation Standards
The entire book must be built as a Docusaurus site with Markdown/MDX. Each chapter must include interactive elements, hands-on exercises, and visual diagrams to enhance comprehension. All content must follow accessibility standards to support diverse learning needs.

### Module Structure
The curriculum must include at minimum 4 Core Modules (ROS 2, Gazebo/Unity, NVIDIA Isaac, VLA) and 1 Capstone Project (Autonomous Humanoid). Each module must contain explanatory diagrams, sample code snippets, and hands-on exercises that build upon previous knowledge while introducing new concepts.

### RAG System Requirements
The RAG system must perform deterministic retrieval from Qdrant with no hallucination. The chatbot must visibly display retrieval sources and maintain answer accuracy by strictly limiting responses to retrieved content. Subagents must be reusable, isolated, and spec-defined for maximum maintainability.

### Security Standards
All API keys must be server-side only with no client exposure. User profiling must not leak personally identifiable information (PII). Authentication and data handling must comply with privacy regulations and industry security best practices.

## Development Workflow

### Content Creation Process
All content must be drafted using Spec-Kit Plus specifications before implementation. Each chapter requires technical review by robotics domain experts, code validation in actual environments, and user experience review for accessibility and clarity before publication.

### Quality Gates
All code examples must pass functional tests in the target environments. Technical content must be validated for accuracy against official documentation. RAG functionality must demonstrate reliable retrieval accuracy and proper source attribution before deployment.

### Deployment Requirements
The system must be deployable via GitHub Pages with automated CI/CD pipelines. All dependencies must be version-locked to ensure reproducible builds. Performance benchmarks must be established and maintained for RAG response times and system reliability.

## Governance

This constitution supersedes all other development practices for this project. Amendments require documentation of the change, approval by the technical steering committee, and a migration plan for existing content. All PRs and reviews must verify compliance with these principles.

All development must follow the defined toolchain of Docusaurus, GitHub Pages, Spec-Kit Plus, Claude Code, OpenAI ChatKit/Agents, FastAPI, Neon Serverless Postgres, Qdrant Cloud, Better-Auth, Gemini Subagents, Agent Skills, ROS 2, Gazebo, Unity, NVIDIA Isaac, and VLA systems.

**Version**: 1.0.0 | **Ratified**: 2025-01-15 | **Last Amended**: 2025-01-15