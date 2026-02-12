# Backend Development Environment - Setup Complete ✅

## Current Status

Your backend development environment is **ready to use**!

### ✅ Installed Components

| Component | Version | Status |
|-----------|---------|--------|
| Python | 3.11.13 | ✅ Configured |
| Virtual Environment | - | ✅ Created (`venv/`) |
| FastAPI | 0.104.1 | ✅ Installed |
| Uvicorn | 0.24.0 | ✅ Installed |
| Litellm | 1.73.6 | ✅ Installed |
| SQLAlchemy | 2.0.23 | ✅ Installed |
| Pydantic | 2.6.0 | ✅ Installed |
| psycopg2 | 2.9.9 | ✅ Installed |

---

## Quick Start (2 minutes)

### 1. Activate Virtual Environment
```bash
cd /home/ryan/workspace/EnAgent/backend
source venv/bin/activate
```

### 2. Configure API Key
```bash
nano .env
# Update: LLM_API_KEY=your_actual_key
```

### 3. Start PostgreSQL
```bash
sudo service postgresql start
```

### 4. Run Backend
```bash
python main.py
```

**Output:** `INFO: Uvicorn running on http://127.0.0.1:8000`

### 5. Test API
```bash
# In another terminal:
curl http://localhost:8000/docs
```

---

## File Structure

```
backend/
├── ✅ venv/                    # Virtual environment (ready)
├── ✅ requirements.txt          # Python packages (installed)
├── ✅ .env                      # Configuration (created)
├── .env.example                # Configuration template
├── main.py                     # FastAPI entry point
├── agent.py                    # LLM agent logic
├── database_service.py         # Database operations
├── models.py                   # SQLAlchemy models
├── schemas.py                  # Pydantic schemas
├── prompt_manager.py           # Prompt loading
├── setup_backend.sh            # Auto setup script
└── prompts/                    # External prompts
    ├── sentence_generation_targeted.txt
    └── translation_evaluation.txt
```

---

## Environment Variables

Your `.env` file is configured for:

```bash
DATABASE_URL=postgresql://user:password@localhost:5432/english_agent

# LLM Configuration
LLM_MODEL=qwen/qwen-turbo
LLM_API_KEY=your_qwen_api_key_here    # ← UPDATE THIS
LLM_TEMPERATURE=0.7
```

**Need to update:**
- Replace `your_qwen_api_key_here` with your actual API key

---

## Database Setup (Next Step)

### Create PostgreSQL Database

**Option 1: Command line (fastest)**
```bash
sudo service postgresql start

sudo -u postgres psql << 'EOF'
CREATE DATABASE english_agent;
\c english_agent
CREATE EXTENSION IF NOT EXISTS vector;
EOF
```

**Option 2: Interactive**
```bash
sudo -u postgres psql
postgres=# CREATE DATABASE english_agent;
postgres=# \c english_agent
english_agent=# CREATE EXTENSION IF NOT EXISTS vector;
english_agent=# \q
```

**Option 3: Using Docker**
```bash
docker run -d \
  --name english_agent_db \
  -e POSTGRES_USER=user \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=english_agent \
  -p 5432:5432 \
  postgres:15
```

### Verify Database Connection

```bash
source venv/bin/activate
python << 'EOF'
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()
db_url = os.getenv("DATABASE_URL")
engine = create_engine(db_url)

try:
    with engine.connect() as conn:
        print("✅ Database connection successful!")
except Exception as e:
    print(f"❌ Connection failed: {e}")
EOF
```

---

## Running the Backend

### Start Server
```bash
cd /home/ryan/workspace/EnAgent/backend
source venv/bin/activate
python main.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete
```

### Access API

- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

### Test with cURL

```bash
# Create user
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser"}'

# Expected response:
# {"id":1,"username":"testuser","created_at":"2024-02-11T..."}
```

---

## LLM API Keys

Choose your preferred LLM provider:

### Qwen (Default - Recommended)
- **Cost**: Very affordable
- **Speed**: Fast
- **Quality**: Good for English teaching
- **Sign up**: https://dashscope.console.aliyun.com/
- **Config**: 
  ```bash
  LLM_MODEL=qwen/qwen-turbo
  LLM_API_KEY=sk-xxx
  ```

### OpenAI GPT-3.5
- **Cost**: Higher
- **Speed**: Very fast
- **Quality**: Excellent
- **Sign up**: https://platform.openai.com/api-keys
- **Config**:
  ```bash
  LLM_MODEL=gpt-3.5-turbo
  LLM_API_KEY=sk-xxx
  ```

### Anthropic Claude 3
- **Cost**: Moderate
- **Speed**: Fast
- **Quality**: Excellent
- **Sign up**: https://console.anthropic.com/
- **Config**:
  ```bash
  LLM_MODEL=claude-3-sonnet-20240229
  LLM_API_KEY=xxx
  ```

### Google Gemini
- **Cost**: Free tier available
- **Speed**: Fast
- **Quality**: Good
- **Sign up**: https://aistudio.google.com/app/apikey
- **Config**:
  ```bash
  LLM_MODEL=gemini-pro
  LLM_API_KEY=xxx
  ```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'fastapi'"
```bash
# Activate venv
source venv/bin/activate

# Reinstall
pip install -r requirements.txt
```

### "psycopg2 connection refused"
```bash
# Start PostgreSQL
sudo service postgresql start

# Verify running
sudo service postgresql status

# Check connection
psql -U postgres -c "\l"
```

### "DATABASE_URL not found or invalid"
```bash
# Check .env file
cat .env | grep DATABASE_URL

# Verify database exists
psql -U postgres -l | grep english_agent

# Update DATABASE_URL in .env with correct credentials
nano .env
```

### "LLM_API_KEY not configured"
```bash
# Check if key is set
cat .env | grep LLM_API_KEY

# Add your key to .env
nano .env

# Restart backend
# Ctrl+C then python main.py
```

### "Port 8000 already in use"
```bash
# Find process on port 8000
lsof -i :8000

# Kill it
kill -9 <PID>

# Or use different port
python main.py --port 8001
```

### "litellm: AuthenticationError"
- Verify API key is correct
- Check API key has not expired
- Try different model to confirm setup works
- Check provider's status page

---

## Development Workflow

### Daily Startup (30 seconds)
```bash
# 1. Navigate to backend
cd /home/ryan/workspace/EnAgent/backend

# 2. Activate venv (shows (venv) in prompt)
source venv/bin/activate

# 3. Start database
sudo service postgresql start

# 4. Run server
python main.py

# 5. Done! API running on http://localhost:8000
```

### Making Changes
```bash
# Edit any file (agent.py, schemas.py, etc.)
nano agent.py

# Server auto-reloads with changes

# Test with curl or browser
curl http://localhost:8000/api/users/1

# Stop: Ctrl+C
```

### Testing
```bash
# Test imports
python -c "from agent import SentenceMakingAgent; print('✅ OK')"

# Run full server test
python main.py &
sleep 2
curl -X POST http://localhost:8000/api/users -H "Content-Type: application/json" -d '{"username":"test"}'
killall python
```

---

## Project Layout

```
EnAgent/
├── backend/               ← You are here
│   ├── venv/              # Virtual environment
│   ├── main.py            # FastAPI application
│   ├── agent.py           # SentenceMakingAgent class
│   ├── requirements.txt    # Dependencies
│   ├── .env               # Configuration (you need to set API key)
│   └── prompts/           # External prompts
├── frontend/              # Next.js React app
├── database/              # SQL initialization scripts
├── docker-compose.yml     # Docker orchestration
└── docs/                  # Documentation
```

---

## Next Steps

1. **✅ Backend environment setup** (DONE)

2. **Configure API Key** (5 min)
   ```bash
   nano backend/.env
   # Update LLM_API_KEY
   ```

3. **Setup Database** (5 min)
   ```bash
   sudo service postgresql start
   sudo -u postgres psql -c "CREATE DATABASE english_agent;"
   ```

4. **Start Backend** (1 min)
   ```bash
   cd backend && source venv/bin/activate && python main.py
   ```

5. **Setup Frontend** (Optional)
   ```bash
   cd frontend && npm install && npm run dev
   ```

6. **Deploy** (See DEPLOYMENT.md)

---

## Useful Commands

| Action | Command |
|--------|---------|
| Activate venv | `source venv/bin/activate` |
| Deactivate venv | `deactivate` |
| Install packages | `pip install -r requirements.txt` |
| Check packages | `pip list` |
| Start PostgreSQL | `sudo service postgresql start` |
| Stop PostgreSQL | `sudo service postgresql stop` |
| Run backend | `python main.py` |
| API docs | Visit http://localhost:8000/docs |
| Test API | `curl http://localhost:8000/docs` |
| Kill process | `kill -9 <PID>` |
| Find process | `lsof -i :8000` |

---

## Documentation

- [Full Setup Guide](../BACKEND_SETUP.md) - Comprehensive step-by-step
- [LiteLLM Migration](../LITELLM_MIGRATION.md) - LLM provider setup
- [Getting Started](../GETTING_STARTED.md) - Quick start guide
- [API Documentation](../API.md) - API endpoint reference

---

## Support

- **Database Issues**: See [Database Troubleshooting](#troubleshooting)
- **LLM Issues**: Check [LiteLLM Docs](https://docs.litellm.ai/)
- **FastAPI Help**: Visit [FastAPI Docs](https://fastapi.tiangolo.com/)
- **PostgreSQL Help**: See [PostgreSQL Docs](https://www.postgresql.org/docs/)

---

**You're all set!** 🎉

Your backend development environment is ready. Start with:
```bash
cd backend && source venv/bin/activate && python main.py
```

Then visit http://localhost:8000/docs to explore the API.

