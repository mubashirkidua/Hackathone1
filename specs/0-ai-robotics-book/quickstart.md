# Quickstart Guide: AI/Spec-Driven Book + RAG Robotics System

**Date**: 2025-12-10
**Feature**: AI/Spec-Driven Book + RAG Robotics System

## Development Environment Setup

### Prerequisites
- Python 3.11+
- Node.js 18+ (for Docusaurus)
- ROS 2 Humble or Iron (for simulation examples)
- Docker (for containerized development)

### Initial Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-robotics-book
   ```

2. **Set up backend environment**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up frontend environment**
   ```bash
   cd book
   npm install
   ```

4. **Configure environment variables**
   Create `.env` file in the backend directory:
   ```env
   DATABASE_URL="your_neon_postgres_connection_string"
   QDRANT_URL="your_qdrant_cloud_url"
   QDRANT_API_KEY="your_qdrant_api_key"
   OPENAI_API_KEY="your_openai_api_key"
   BETTER_AUTH_SECRET="your_auth_secret"
   BETTER_AUTH_URL="http://localhost:3000"
   ```

## Running the Applications

### Running the Docusaurus Book
```bash
cd book
npm start
```
The book will be available at http://localhost:3000

### Running the Backend API
```bash
cd backend
python -m uvicorn src.main:app --reload --port 8000
```
The API will be available at http://localhost:8000

### Running Simulation Examples
For ROS 2 examples:
```bash
# Terminal 1: Start ROS 2 daemon
source /opt/ros/humble/setup.bash  # or iron
ros2 daemon start

# Terminal 2: Run example
source /opt/ros/humble/setup.bash
cd simulation/ros2_examples
python3 your_example.py
```

## Development Workflow

### Adding New Book Content
1. Create new MDX files in `book/docs/module-X/`
2. Update `book/sidebars.js` to include the new content
3. Add content to the embedding database:
   ```bash
   python backend/scripts/add_embeddings.py --file path/to/new/content
   ```

### Creating Personalized Content
1. Update the user profile schema if needed
2. Modify the personalization algorithm in `backend/src/services/personalization.py`
3. Test with different user profiles

### Extending the RAG System
1. Add new content to the vector database:
   ```bash
   python backend/scripts/update_embeddings.py
   ```
2. Update the retrieval logic in `backend/src/services/rag_service.py`
3. Test the RAG functionality through the API

### Running Tests
```bash
# Backend tests
cd backend
python -m pytest tests/

# Frontend tests
cd book
npm test
```

## Deployment

### Deploying the Book to GitHub Pages
1. Build the book:
   ```bash
   cd book
   npm run build
   ```
2. The static files will be in the `build/` directory
3. Configure GitHub Pages to serve from the `build/` directory (or the `gh-pages` branch if using deployment workflow)

### Deploying the Backend
1. Deploy the backend to a cloud provider
2. Set up environment variables
3. Ensure the domain is configured to match the auth callback URLs

## Useful Commands

```bash
# Format code
cd backend
black src/
flake8 src/

cd book
npm run format

# Run linter
cd backend
flake8 src/

cd book
npm run lint

# Build documentation
cd book
npm run build

# Update embeddings in vector database
cd backend
python scripts/update_embeddings.py

# Run simulation tests
source /opt/ros/humble/setup.bash
cd simulation
python -m pytest tests/
```

## Troubleshooting

### Common Issues

1. **Missing ROS 2 dependencies**:
   - Ensure ROS 2 Humble/Iron is properly installed
   - Run `source /opt/ros/humble/setup.bash` before executing ROS commands

2. **Database connection errors**:
   - Check your Neon Postgres connection string
   - Ensure your environment variables are set

3. **Vector database connection errors**:
   - Verify your Qdrant Cloud credentials
   - Check network connectivity to Qdrant Cloud

4. **Authentication errors**:
   - Ensure Better-Auth is properly configured
   - Verify callback URLs match your deployment