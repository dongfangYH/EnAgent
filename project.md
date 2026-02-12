# English Learning Agent Project

## Project Overview

This project is an AI-powered agent system designed to assist users in learning English through interactive sentence-making exercises. The frontend is built with Next.js for a responsive user interface, while the backend uses LangChain to implement the AI agent logic. Persistent data is stored in a PostgreSQL database, with pgvector extension for vector storage to handle embeddings of user historical sentence expressions (e.g., for similarity-based targeted practice). The entire application is containerized using Docker for frontend and backend, and orchestrated with Docker Compose for easy local deployment and running.

The project runs locally, eliminating the need for complex user authentication or cloud services. Users simply input a username on first access; if it doesn't exist, it's created in the database, allowing immediate access to the main interface.

## Purpose

The primary goal is to help users improve their English skills by:
- Providing targeted sentence translation exercises from Chinese to English.
- Evaluating user responses with detailed feedback, scoring, and suggestions.
- Tracking errors and weaknesses over time for personalized practice.
- Offering statistical insights into user progress and common mistakes.

## Technologies

- **Frontend**: Next.js (for UI, routing, and API integration).
- **Backend**: LangChain (for AI agent implementation, including LLM integration for sentence generation, evaluation, and suggestions). Use Python for the backend server (e.g., with FastAPI or Flask to expose APIs).
- **Database**: PostgreSQL with pgvector extension (for relational data and vector embeddings).
  - Install pgvector: `CREATE EXTENSION pgvector;`
- **AI Model**: Integrate with an LLM (e.g., OpenAI GPT via LangChain) for sentence generation, evaluation, scoring, error detection, and suggestions.
- **Deployment**: Docker for containerizing frontend and backend; Docker Compose for building and running the full stack locally.
- **Other**: Use embeddings (e.g., OpenAI Embeddings) for vector storage of user English sentences, enabling similarity searches for targeted exercises.

## Features

### 1. Sentence Making Agent
- The agent randomly generates a Chinese sentence (1-2 sentences in length by default).
- The user translates it into English.
- The agent evaluates the user's English expression:
  - Assigns a score (details in Scoring Criteria below).
  - Points out improper expressions, grammar errors, and specific issues (e.g., tense problems, preposition misuse).
  - Provides suggestions for better expressions.
- Records user errors (e.g., tense issues, preposition errors, specific expression mistakes) and persists them to the database.
- For subsequent practices, uses historical error data to generate targeted sentences focusing on weak areas.
- If no historical data exists (e.g., for new users), the agent generates random sentences based on the LLM's inherent knowledge.
- Currently supports only "Chinese-to-English" exercises.

### 2. Statistics Page
- Users can view their English expression weaknesses.
- Displays:
  - Error type proportions (e.g., article missing as the highest percentage) via a pie chart.
  - Total practice sessions count.
  - Historical score trends via a line chart.
- Supports filtering by week or month.

### 3. Frontend Workflow
- Users select a specific practice agent (e.g., Sentence Making Agent; currently only "Chinese-to-English" is supported).
- After selection, enters a chat-like practice interface.
- The agent generates sentences based on user weaknesses (if historical data available) or randomly.
- User inputs English translation.
- Agent responds with score, error highlights, suggestions, and better expressions.
- Integrates with backend APIs for real-time interactions.

### 4. User Management
- Simple and local: No complex authentication.
- On first access, user inputs a username.
- If the username doesn't exist, create it in the database and proceed to the main interface.
- All data is associated with the user ID for personalization.

### 5. Scoring Criteria
- Evaluation across 5 dimensions, each worth up to 20 points (total 100 points):
  - Grammar: Correctness of sentence structure and rules.
  - Vocabulary: Appropriate word choice and usage.
  - Accuracy: How precisely the English conveys the original Chinese meaning.
  - Fluency: Naturalness and idiomatic expression (whether it sounds native-like).
  - Completeness: Whether the expression fully covers the original sentence without omissions.

### 6. Sentence Generation without History
- If no historical data, rely on LLM's built-in knowledge to generate random Chinese sentences.

### 7. Additional Notes
- Vector database (pgvector) stores embeddings of user historical English sentences for similarity-based targeting in future exercises (e.g., retrieve similar erroneous sentences to generate related practices).

## Database Schema

The database uses PostgreSQL with the following schema to store users, practices, scores, and errors. Vectors are used for embeddings to support targeted practice via similarity searches.

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE practices (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    chinese_sentence TEXT NOT NULL, 
    user_english TEXT NOT NULL,  
    better_english TEXT,  
    total_score SMALLINT NOT NULL CHECK (total_score BETWEEN 0 AND 100),  
    embedding VECTOR(1536),  
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TYPE score_dimension AS ENUM ('grammar', 'vocabulary', 'accuracy', 'fluency', 'completeness');

CREATE TABLE scores (
    id SERIAL PRIMARY KEY,
    practice_id INTEGER REFERENCES practices(id) ON DELETE CASCADE, 
    dimension score_dimension NOT NULL, 
    score SMALLINT NOT NULL CHECK (score BETWEEN 0 AND 20),  
    UNIQUE (practice_id, dimension)  
);

CREATE TABLE errors (
    id SERIAL PRIMARY KEY,
    practice_id INTEGER REFERENCES practices(id) ON DELETE CASCADE,  
    error_type VARCHAR(50) NOT NULL, 
    description TEXT, 
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_practices_user_created ON practices(user_id, created_at);
CREATE INDEX idx_errors_practice_type ON errors(practice_id, error_type);
CREATE INDEX idx_scores_practice ON scores(practice_id);
```

## Deployment Instructions

- **Docker Setup**:
  - Containerize the frontend (Next.js) in one Docker image.
  - Containerize the backend (LangChain/Python) in another Docker image.
  - Include PostgreSQL in a separate container with pgvector installed.
- **Docker Compose**:
  - Define services for frontend, backend, and database.
  - Ensure volumes for database persistence.
  - Expose ports (e.g., frontend on 3000, backend on 8000).
  - Build and run with `docker-compose up`.

This schema and setup provide a complete, self-contained project ready for implementation.