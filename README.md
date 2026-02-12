# English Learning Agent - Complete Implementation

A comprehensive AI-powered English learning system built with Next.js, FastAPI, LangChain, and PostgreSQL with pgvector.

## 🎯 Project Overview

The English Learning Agent is an interactive platform that helps users improve their English skills through:
- **Sentence Translation Exercises**: Users translate Chinese sentences to English
- **AI-Powered Evaluation**: LangChain-based agents evaluate translations across 5 dimensions
- **Personalized Practice**: System adapts exercises based on user's error history
- **Progress Tracking**: Comprehensive statistics and analytics with charts
- **Local Deployment**: Runs entirely locally with Docker Compose

## 📁 Project Structure

```
EnAgent/
├── frontend/                 # Next.js frontend application
│   ├── app/                  # Next.js App Router pages
│   ├── components/           # React components
│   ├── lib/                  # Utilities and API client
│   ├── styles/               # Global styles
│   ├── package.json
│   ├── Dockerfile
│   └── tailwind.config.js
├── backend/                  # FastAPI backend server
│   ├── main.py              # FastAPI application
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── agent.py             # LangChain agent implementation
│   ├── database_service.py  # Database service layer
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── database/                 # Database initialization
│   └── init.sql             # SQL schema and setup
├── docker-compose.yml        # Docker Compose configuration
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- OpenAI API key

### Setup Instructions

1. **Clone and Navigate**
   ```bash
   cd /home/ryan/workspace/EnAgent
   ```

2. **Configure Environment Variables**
   ```bash
   # Backend
   cp backend/.env.example backend/.env
   # Edit backend/.env and add your OpenAI API key:
   # OPENAI_API_KEY=sk-...
   
   # Frontend
   cp frontend/.env.example frontend/.env
   ```

3. **Build and Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

4. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - Database: localhost:5432

### Initial User Setup
1. Open http://localhost:3000 in your browser
2. Enter a username (creates a new user if doesn't exist)
3. Click "Start Learning"

## 🏗️ System Architecture

### Frontend (Next.js)
- **User Login**: Simple username-based authentication
- **Practice Interface**: Chat-like interface for sentence translation
- **Statistics Dashboard**: Visual analytics with charts
- **Real-time Updates**: Live feedback from AI agent

### Backend (FastAPI + LangChain)
- **REST API**: FastAPI endpoints for all operations
- **AI Agent**: LangChain-based sentence evaluation system
- **Database Integration**: SQLAlchemy ORM with PostgreSQL
- **Vector Embeddings**: pgvector for similarity-based practice generation

### Database (PostgreSQL + pgvector)
- **Users**: User accounts and metadata
- **Practices**: Chinese-English sentence pairs with scores
- **Scores**: 5-dimensional evaluation scores (grammar, vocabulary, accuracy, fluency, completeness)
- **Errors**: Error tracking for targeted practice
- **Embeddings**: Vector representations for similarity searches

## 📊 Key Features

### 1. Sentence Making Agent
```
Flow:
User enters username
↓
Agent generates Chinese sentence (random or targeted)
↓
User provides English translation
↓
Agent evaluates across 5 dimensions
↓
Agent provides score, errors, and suggestions
↓
Data stored in database for future reference
```

### 2. Scoring System (0-100 points)
- **Grammar** (0-20): Sentence structure and rule correctness
- **Vocabulary** (0-20): Word choice and usage appropriateness
- **Accuracy** (0-20): Precision in conveying original meaning
- **Fluency** (0-20): Naturalness and idiomatic expression
- **Completeness** (0-20): Coverage of original content

### 3. Adaptive Learning
- Tracks user errors over time
- Generates targeted sentences focusing on weak areas
- Falls back to random sentences for new users

### 4. Statistics & Analytics
- **Error Trends**: Pie chart showing error type distribution
- **Score Trends**: Line chart showing performance over time
- **Period Filtering**: View stats for all time, month, or week
- **Error Breakdown**: Detailed table of error types and percentages

## 🔧 API Endpoints

### Users
- `POST /api/users` - Create or get user
- `GET /api/users/{user_id}` - Get user details

### Practice
- `POST /api/practice/generate` - Generate Chinese sentence
- `POST /api/practice/evaluate` - Evaluate English translation

### Statistics
- `GET /api/statistics/{user_id}` - Get user statistics (with optional period param)

### Health
- `GET /api/health` - Health check

## 🗄️ Database Schema

### users
```sql
id (SERIAL PRIMARY KEY)
username (VARCHAR(50) UNIQUE NOT NULL)
created_at (TIMESTAMP WITH TIME ZONE)
```

### practices
```sql
id (SERIAL PRIMARY KEY)
user_id (INTEGER, FK to users)
chinese_sentence (TEXT)
user_english (TEXT)
better_english (TEXT)
total_score (SMALLINT 0-100)
embedding (VECTOR(1536)) - For pgvector
created_at (TIMESTAMP WITH TIME ZONE)
```

### scores
```sql
id (SERIAL PRIMARY KEY)
practice_id (INTEGER, FK to practices)
dimension (ENUM: grammar, vocabulary, accuracy, fluency, completeness)
score (SMALLINT 0-20)
UNIQUE(practice_id, dimension)
```

### errors
```sql
id (SERIAL PRIMARY KEY)
practice_id (INTEGER, FK to practices)
error_type (VARCHAR(50))
description (TEXT)
created_at (TIMESTAMP WITH TIME ZONE)
```

## 🤖 LangChain Integration

The backend uses LangChain for:
1. **Sentence Generation**: ChatOpenAI generates targeted Chinese sentences
2. **Translation Evaluation**: ChatOpenAI evaluates English translations
3. **Error Detection**: Identifies specific error types
4. **Suggestions**: Provides improvement recommendations
5. **Better Expression**: Generates correct alternative translations

### Agent Features
- **Adaptive Generation**: Uses error history for targeted sentence creation
- **JSON Output Parsing**: Structures evaluation results for frontend
- **Fallback Mechanisms**: Graceful handling of LLM errors
- **Temperature Control**: Balanced randomness (0.7) for diverse exercises

## 🐳 Docker Setup

### Services
1. **PostgreSQL with pgvector**: Database with vector support
2. **FastAPI Backend**: Python application server
3. **Next.js Frontend**: React application with routing

### Environment Variables
```bash
# Backend (.env)
DATABASE_URL=postgresql://user:password@postgres:5432/english_agent
OPENAI_API_KEY=your_openai_api_key

# Frontend (.env)
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

### Running Commands
```bash
# Start all services
docker-compose up

# Build from scratch
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f [service-name]
```

## 📦 Dependencies

### Frontend
- Next.js 14
- React 18
- Tailwind CSS
- Recharts (for charts)
- Axios (for API calls)

### Backend
- FastAPI
- SQLAlchemy
- LangChain
- OpenAI
- psycopg2
- python-dotenv

### Database
- PostgreSQL 15+
- pgvector extension

## 🔒 Security Notes

- **Local Deployment**: No external authentication required
- **CORS Enabled**: All origins allowed (configure as needed)
- **Environment Variables**: Sensitive keys stored in .env files
- **Database**: Runs in Docker with default credentials (change in production)

## 🚧 Development

### Local Development (without Docker)
```bash
# Backend setup
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Frontend setup (in another terminal)
cd frontend
npm install
npm run dev
```

### Database Connection
```bash
# Connect to PostgreSQL
psql -h localhost -U user -d english_agent
# Password: password
```

## 📈 Future Enhancements

Potential improvements for the system:
- Multiple practice types (listening, reading comprehension)
- User leaderboards and challenges
- Mobile application
- Advanced analytics and progress reports
- Integration with multiple LLMs
- Speech recognition for pronunciation practice
- Vector similarity-based exercise recommendations

## 🤝 Contributing

The project is fully implemented with all core features. Feel free to extend with:
- Additional practice modes
- Enhanced UI/UX
- Performance optimizations
- Additional analytics

## 📝 License

Open source project for educational purposes.

## 🆘 Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL is running
docker-compose logs postgres

# Verify database exists
docker exec english_agent_db psql -U user -l
```

### API Connection Issues
```bash
# Check backend is running
docker-compose logs backend

# Test health endpoint
curl http://localhost:8000/api/health
```

### OpenAI API Issues
- Ensure OPENAI_API_KEY is set correctly
- Check API quota and billing
- Verify model availability (gpt-3.5-turbo)

### Frontend Build Issues
```bash
# Clear cache and rebuild
docker-compose down
docker-compose up --build
```

## 📞 Support

For issues or questions, refer to the API documentation at http://localhost:8000/docs when the services are running.
