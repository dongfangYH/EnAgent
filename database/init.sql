CREATE EXTENSION IF NOT EXISTS vector;

-- Drop existing types if they exist (for idempotency)
DROP TYPE IF EXISTS score_dimension CASCADE;

-- Create ENUM type
CREATE TYPE score_dimension AS ENUM ('grammar', 'vocabulary', 'accuracy', 'fluency', 'completeness');

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create practice_sessions table
CREATE TABLE IF NOT EXISTS practice_sessions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    sentence VARCHAR(500) NOT NULL,
    user_response TEXT NOT NULL,
    feedback TEXT,
    scores JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_practice_sessions_user_id ON practice_sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);