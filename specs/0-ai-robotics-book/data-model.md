# Data Model: AI/Spec-Driven Book + RAG Robotics System

**Date**: 2025-12-10
**Feature**: AI/Spec-Driven Book + RAG Robotics System

## Core Entities

### User
**Description**: Represents a registered user of the educational platform

**Fields**:
- id (UUID, primary key)
- email (string, unique, required)
- name (string, required)
- created_at (timestamp, required)
- updated_at (timestamp, required)
- last_login_at (timestamp, optional)
- is_verified (boolean, default: false)

**Relationships**:
- One-to-many with UserProfile
- One-to-many with UserProgress

**Validation**:
- Email must be valid email format
- Name must be 1-100 characters
- Created_at must be in the past

### UserProfile
**Description**: Stores detailed profile information for personalization

**Fields**:
- id (UUID, primary key)
- user_id (UUID, foreign key to User, required)
- background (string, enum: "software", "hardware", "hybrid", "none", default: "none")
- experience_level (string, enum: "beginner", "intermediate", "advanced", default: "beginner")
- preferred_language (string, default: "en")
- interests (JSON, default: [])
- created_at (timestamp, required)
- updated_at (timestamp, required)

**Relationships**:
- Many-to-one with User (user_id)
- One-to-many with PersonalizedContent

**Validation**:
- User_id must reference an existing User
- Background must be one of the allowed values
- Experience_level must be one of the allowed values
- Preferred_language must be a valid language code
- Interests must be an array of strings

### PersonalizedContent
**Description**: Stores personalized versions of book content based on user profile

**Fields**:
- id (UUID, primary key)
- user_id (UUID, foreign key to User, required)
- content_id (string, required)
- personalized_text (text, required)
- created_at (timestamp, required)
- updated_at (timestamp, required)

**Relationships**:
- Many-to-one with User (user_id)

**Validation**:
- User_id must reference an existing User
- Content_id must not be empty
- Personalized_text must not be empty

### ChapterContent
**Description**: Stores the base content for each chapter

**Fields**:
- id (UUID, primary key)
- module_id (string, required)
- chapter_number (integer, required)
- title (string, required)
- content (text, required)
- urdu_content (text, optional)
- embedding_id (string, optional)
- created_at (timestamp, required)
- updated_at (timestamp, required)

**Relationships**:
- One-to-many with Quiz (via module_id and chapter_number)

**Validation**:
- Module_id must be in format "module-X" where X is a number
- Chapter_number must be positive
- Title must be 1-200 characters
- Content must not be empty

### Quiz
**Description**: Stores quiz questions associated with chapters

**Fields**:
- id (UUID, primary key)
- content_id (UUID, foreign key to ChapterContent, required)
- question (text, required)
- options (JSON, required)
- correct_answer (string, required)
- explanation (text, optional)
- difficulty (string, enum: "easy", "medium", "hard", default: "medium")
- created_at (timestamp, required)

**Relationships**:
- Many-to-one with ChapterContent (content_id)

**Validation**:
- Content_id must reference an existing ChapterContent
- Question must not be empty
- Options must be an array with 2-6 strings
- Correct_answer must be one of the options

### UserProgress
**Description**: Tracks user progress through the course

**Fields**:
- id (UUID, primary key)
- user_id (UUID, foreign key to User, required)
- module_id (string, required)
- chapter_number (integer, required)
- completed_at (timestamp, optional)
- quiz_score (integer, optional, range: 0-100)
- time_spent_seconds (integer, default: 0)
- created_at (timestamp, required)
- updated_at (timestamp, required)

**Relationships**:
- Many-to-one with User (user_id)

**Validation**:
- User_id must reference an existing User
- Module_id must be in format "module-X" where X is a number
- Chapter_number must be positive
- Quiz_score must be between 0-100 if provided
- Time_spent_seconds must be non-negative

### VectorEmbedding
**Description**: Stores vector embeddings for RAG retrieval

**Fields**:
- id (UUID, primary key)
- content_id (string, required)
- vector_data (JSON, required)
- content_type (string, enum: "chapter", "section", "code_block", default: "chapter")
- metadata (JSON, optional)
- created_at (timestamp, required)

**Validation**:
- Content_id must not be empty
- Vector_data must be a valid array of numbers
- Content_type must be one of allowed values

### RAGSession
**Description**: Tracks RAG chatbot interactions

**Fields**:
- id (UUID, primary key)
- user_id (UUID, foreign key to User, optional)
- query (text, required)
- response (text, required)
- sources (JSON, required)
- created_at (timestamp, required)
- tokens_used (integer, default: 0)

**Relationships**:
- Many-to-one with User (user_id)

**Validation**:
- Query must not be empty
- Response must not be empty
- Sources must be an array of source references
- Tokens_used must be non-negative

## State Transitions

### User Registration Flow
1. User creates account → User.is_verified = false
2. User verifies email → User.is_verified = true

### Content Personalization Flow
1. User updates profile → UserProfile.updated_at changes
2. System generates personalized content → PersonalizedContent.created_at
3. User views personalized content → System caches result for future access

### Quiz Attempt Flow
1. User starts quiz → UserProgress.time_spent_seconds begins counting
2. User completes quiz → UserProgress.quiz_score and completed_at updated
3. System stores results → UserProgress.updated_at changes

### RAG Session Flow
1. User makes query → RAGSession created with query
2. System processes query → Sources and response populated
3. System returns results → RAGSession.completed (implicitly when response is returned)