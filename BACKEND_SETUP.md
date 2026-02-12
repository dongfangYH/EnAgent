# Backend Development Environment Setup

## Quick Start (5 minutes)

### 1. Prerequisites
- Python 3.11.13 ✓ (already set)
- PostgreSQL (local or Docker)
- LLM API Key (Qwen, OpenAI, Claude, etc.)

### 2. Create Virtual Environment
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**Expected output:** `Successfully installed ... litellm-1.73.6 ...`

### 4. Configure Environment
```bash
cp .env.example .env
nano .env  # Edit with your API key
```

Update `.env`:
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/english_agent

# LLM Configuration
LLM_MODEL=qwen/qwen-turbo
LLM_API_KEY=your_api_key_here  # Replace with your key
LLM_TEMPERATURE=0.7
```

### 5. Setup Database

**Option A: PostgreSQL Local (Linux/Mac)**
```bash
# Start PostgreSQL
sudo service postgresql start

# Create database and user
sudo -u postgres psql << 'EOF'
CREATE USER english_user WITH PASSWORD 'english_password';
CREATE DATABASE english_agent OWNER english_user;
\c english_agent
CREATE EXTENSION IF NOT EXISTS vector;
EOF

# Update .env
DATABASE_URL=postgresql://english_user:english_password@localhost:5432/english_agent
```

**Option B: PostgreSQL Docker**
```bash
# Start PostgreSQL in Docker
docker run -d \
  --name english_agent_db \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=english_agent \
  -p 5432:5432 \
  postgres:15

# Create pgvector extension
docker exec english_agent_db psql -U user -d english_agent -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

### 6. Verify Database Connection
```bash
source venv/bin/activate
python << 'EOF'
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()
db_url = os.getenv("DATABASE_URL")
engine = create_engine(db_url)

try:
    with engine.connect() as conn:
        print("✅ Database connected successfully!")
except Exception as e:
    print(f"❌ Error: {e}")
EOF
```

### 7. Run Backend Server
```bash
source venv/bin/activate
python main.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### 8. Test API
```bash
# In another terminal
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser"}'

# Expected response:
# {"id":1,"username":"testuser","created_at":"2024-02-11T..."}
```

---

## Full Setup Guide

### Step 1: Python Environment Setup

```bash
# Check Python version
python --version  # Should be 3.11.13

# Navigate to backend
cd /home/ryan/workspace/EnAgent/backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate
# On Windows: venv\Scripts\activate
# On macOS (fish): source venv/bin/activate.fish

# Verify activation (should show venv in prompt)
which python
```

### Step 2: Install Dependencies

```bash
# Upgrade pip, setuptools, wheel
pip install --upgrade pip setuptools wheel

# Install requirements
pip install -r requirements.txt

# Verify installation
pip list | grep -E "fastapi|uvicorn|litellm|sqlalchemy"
```

**Dependencies installed:**
- FastAPI 0.104.1 - Web framework
- Uvicorn 0.24.0 - ASGI server
- LiteLLM 1.73.6 - Multi-LLM provider
- SQLAlchemy 2.0.23 - ORM
- Pydantic 2.4.2 - Data validation
- psycopg2-binary 2.9.9 - PostgreSQL driver
- python-dotenv 1.0.0 - Environment variables
- langchain 0.1.4 - LLM orchestration

### Step 3: Database Setup

#### PostgreSQL Installation Check

**Linux:**
```bash
sudo service postgresql status
# If not running:
sudo service postgresql start
```

**macOS:**
```bash
brew services start postgresql
# If not installed: brew install postgresql
```

**Windows:**
- Download from https://www.postgresql.org/download/windows/
- Or use PostgreSQL Docker (see below)

#### Create Database

```bash
# Connect to PostgreSQL
sudo -u postgres psql

# Inside psql:
CREATE DATABASE english_agent;
CREATE EXTENSION IF NOT EXISTS vector;

# Verify
\l
```

Or use SQL file:
```bash
psql -U postgres -f /home/ryan/workspace/EnAgent/database/init.sql
```

#### Update Database URL

Edit `backend/.env`:
```bash
# For local PostgreSQL with default config:
DATABASE_URL=postgresql://postgres:password@localhost:5432/english_agent

# For custom PostgreSQL user:
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/english_agent
```

### Step 4: Configure LLM

Edit `backend/.env`:

```bash
# Default: Qwen (Alibaba - recommended for cost)
LLM_MODEL=qwen/qwen-turbo
LLM_API_KEY=your_qwen_api_key

# Alternative: OpenAI
LLM_MODEL=gpt-3.5-turbo
LLM_API_KEY=sk-your-openai-key

# Alternative: Anthropic Claude
LLM_MODEL=claude-3-sonnet-20240229
LLM_API_KEY=your-anthropic-key

# Optional: Temperature (default 0.7)
LLM_TEMPERATURE=0.7
```

**Getting API Keys:**
- **Qwen**: https://dashscope.console.aliyun.com/
- **OpenAI**: https://platform.openai.com/api-keys
- **Anthropic**: https://console.anthropic.com/
- **Google**: https://aistudio.google.com/app/apikey

### Step 5: Verify Setup

```bash
# Activate venv
source venv/bin/activate

# Check Python packages
python -c "import fastapi; import litellm; print('✅ Packages OK')"

# Test database connection
python << 'EOF'
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()
url = os.getenv("DATABASE_URL")
engine = create_engine(url)

try:
    with engine.connect() as conn:
        print("✅ Database connection OK")
except Exception as e:
    print(f"❌ Database error: {e}")
EOF

# Test LLM config
python << 'EOF'
from dotenv import load_dotenv
import os

load_dotenv()
print(f"✅ Model: {os.getenv('LLM_MODEL')}")
print(f"✅ API Key: {'***' + os.getenv('LLM_API_KEY')[-4:] if os.getenv('LLM_API_KEY') else 'NOT SET'}")
EOF
```

### Step 6: Run Backend

```bash
# Activate venv
source venv/bin/activate

# Start server
python main.py

# You should see:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# INFO:     Application startup complete
```

### Step 7: Test API

In another terminal:

```bash
# Create user
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"john"}'

# Response example:
# {"id":1,"username":"john","created_at":"2024-02-11T10:30:00"}

# Get user
curl http://localhost:8000/api/users/1

# Get practice sentence
curl -X POST http://localhost:8000/api/practices \
  -H "Content-Type: application/json" \
  -d '{"user_id":1}'
```

---

## Project Structure

```
backend/
├── main.py                 # FastAPI app entry point
├── agent.py               # SentenceMakingAgent (LLM logic)
├── models.py              # SQLAlchemy models
├── schemas.py             # Pydantic request/response schemas
├── database_service.py    # Database operations
├── prompt_manager.py      # External prompt loading
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # (Create this) Environment config
├── venv/                  # (Create this) Virtual environment
├── prompts/               # External prompt templates
│   ├── sentence_generation_targeted.txt
│   ├── translation_evaluation.txt
│   └── README.md
└── Dockerfile             # Docker image definition
```

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'fastapi'`
**Solution:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: `psycopg2 connection refused`
**Solution:**
```bash
# Start PostgreSQL
sudo service postgresql start

# Verify it's running
sudo service postgresql status

# Test connection
psql -U postgres -c "\l"
```

### Issue: `LLM_API_KEY not set or invalid`
**Solution:**
1. Check `.env` file exists
2. Verify API key is correct: `cat .env | grep LLM_API_KEY`
3. Add to `.env`: `LLM_API_KEY=your_actual_key`
4. Restart server: `Ctrl+C` then `python main.py`

### Issue: `litellm: rate limit exceeded`
**Solution:**
- Check API quota in provider dashboard
- Try different model: `LLM_MODEL=gpt-3.5-turbo`
- Reduce request frequency

### Issue: Port 8000 already in use
**Solution:**
```bash
# Kill process on port 8000
lsof -ti :8000 | xargs kill -9

# Or use different port
python main.py --port 8001
```

### Issue: `pgvector extension not found`
**Solution:**
```bash
# Install pgvector
sudo apt-get install postgresql-15-pgvector

# Or in psql:
CREATE EXTENSION IF NOT EXISTS vector;
```

---

## Development Workflow

### Daily Startup

```bash
# 1. Navigate to backend
cd /home/ryan/workspace/EnAgent/backend

# 2. Activate virtual environment
source venv/bin/activate

# 3. Start database (if needed)
sudo service postgresql start

# 4. Run server
python main.py

# 5. Server runs on http://localhost:8000
# 6. API docs on http://localhost:8000/docs
```

### Making Changes

```bash
# 1. Edit files (agent.py, main.py, etc.)
nano agent.py

# 2. Server auto-reloads (if using --reload)
# 3. Test with curl or Postman
curl http://localhost:8000/api/users/1

# 4. Stop server: Ctrl+C
```

### Testing

```bash
# Test database
python -c "from database_service import DatabaseService; print('✅ DB OK')"

# Test agent
python << 'EOF'
from agent import SentenceMakingAgent
from database_service import DatabaseService
print("✅ Agent imports OK")
EOF

# Test API
python main.py &
sleep 2
curl -X POST http://localhost:8000/api/users -H "Content-Type: application/json" -d '{"username":"test"}'
```

---

## Environment Checklist

- [ ] Python 3.11.13 installed
- [ ] Virtual environment created (`venv/`)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with API key
- [ ] PostgreSQL running
- [ ] Database `english_agent` created
- [ ] `pgvector` extension installed
- [ ] Backend server running (`python main.py`)
- [ ] API accessible (`curl http://localhost:8000/docs`)

---

## Quick Reference

| Task | Command |
|------|---------|
| Activate venv | `source venv/bin/activate` |
| Install deps | `pip install -r requirements.txt` |
| Start DB | `sudo service postgresql start` |
| Run backend | `python main.py` |
| Test API | `curl http://localhost:8000/docs` |
| Check logs | `tail -f main.py output` |
| Stop server | `Ctrl+C` |
| Deactivate venv | `deactivate` |

---

## Next Steps

1. ✅ Setup complete!
2. Backend running on `http://localhost:8000`
3. API documentation available at `http://localhost:8000/docs`
4. For frontend setup, see `../GETTING_STARTED.md`
5. For deployment, see `../DEPLOYMENT.md`

