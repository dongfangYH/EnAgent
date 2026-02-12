# Quick Reference Guide

## 🚀 Start Using the Application

### Option 1: Using Docker Compose (Recommended)
```bash
cd /home/ryan/workspace/EnAgent

# Setup (first time only)
chmod +x setup.sh start.sh
./setup.sh

# Edit backend/.env and add your OpenAI API key
nano backend/.env

# Start the application
./start.sh

# Application will be at: http://localhost:3000
```

### Option 2: Manual Docker Commands
```bash
# Build images
docker-compose build

# Start services
docker-compose up

# Stop services
docker-compose down

# View logs
docker-compose logs -f
```

### Option 3: Local Development
```bash
# Backend (Terminal 1)
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py

# Frontend (Terminal 2)
cd frontend
npm install
npm run dev
```

## 📍 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend App | http://localhost:3000 | Main application |
| Backend API | http://localhost:8000 | REST API |
| API Docs | http://localhost:8000/docs | Interactive documentation |
| Database | localhost:5432 | PostgreSQL |

## 🔑 Configuration

### Add OpenAI API Key
```bash
# Edit backend/.env
OPENAI_API_KEY=sk-your-key-here
```

### Change Database Credentials
Edit `docker-compose.yml` and update:
```yaml
environment:
  POSTGRES_USER: user
  POSTGRES_PASSWORD: password
```

## 📋 Common Tasks

### Create a New User
```bash
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username": "alice"}'
```

### Generate a Practice Sentence
```bash
curl -X POST http://localhost:8000/api/practice/generate \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'
```

### Get User Statistics
```bash
curl "http://localhost:8000/api/statistics/1?period=week"
```

### View Database
```bash
# Connect to PostgreSQL
docker exec -it english_agent_db psql -U user -d english_agent

# Inside psql:
\dt              # List tables
SELECT * FROM users;
SELECT * FROM practices;
```

## 🐛 Troubleshooting

### Services Won't Start
```bash
# Check Docker is running
docker --version

# View error logs
docker-compose logs

# Rebuild from scratch
docker-compose down
docker-compose up --build
```

### OpenAI API Errors
- Verify API key in `backend/.env`
- Check account has credits
- Ensure network connection

### Database Connection Issues
```bash
# Check if database is running
docker-compose ps

# Restart database
docker-compose restart postgres
```

### Frontend Not Connecting to API
- Verify backend is running: `curl http://localhost:8000/api/health`
- Check `frontend/.env` has correct API URL
- Clear browser cache and reload

## 📚 Documentation

- **README.md** - Full project overview
- **DEVELOPMENT.md** - Development setup guide
- **API.md** - Complete API reference
- **IMPLEMENTATION_SUMMARY.md** - Implementation details
- **project.md** - Original specifications

## 🎯 Workflow

1. Open http://localhost:3000
2. Enter username and click "Start Learning"
3. Click "Start Practice Session"
4. Translate the Chinese sentence to English
5. Submit and receive feedback
6. View statistics on "Statistics" tab
7. Practice continues with targeted content

## 💾 File Locations

```
/home/ryan/workspace/EnAgent/
├── Frontend Code     → ./frontend/
├── Backend Code      → ./backend/
├── Database Schema   → ./database/init.sql
├── Configuration     → ./docker-compose.yml
├── Documentation     → *.md files
└── Scripts          → setup.sh, start.sh
```

## 🔧 Useful Commands

```bash
# Docker
docker-compose up          # Start services
docker-compose down        # Stop services
docker-compose logs -f     # View logs
docker-compose restart     # Restart services

# Database
docker exec -it english_agent_db psql -U user -d english_agent

# Backend
cd backend && python main.py

# Frontend
cd frontend && npm run dev

# API Test
curl http://localhost:8000/api/health
```

## 📞 Support Resources

- **API Docs**: http://localhost:8000/docs (when running)
- **Code Comments**: Check inline documentation in source files
- **README.md**: Comprehensive documentation
- **API.md**: Detailed endpoint documentation

## ✅ Checklist Before Production

- [ ] OpenAI API key configured
- [ ] Database credentials changed from defaults
- [ ] CORS properly configured
- [ ] Environment variables set
- [ ] Docker images built successfully
- [ ] All services running and healthy
- [ ] Backend and frontend connected
- [ ] Statistics dashboard working

## 🆘 Quick Fixes

### Clear Everything and Start Fresh
```bash
docker-compose down -v
rm -rf frontend/node_modules frontend/.next
docker-compose up --build
```

### Reset Database
```bash
docker exec english_agent_db psql -U user -d english_agent -f /docker-entrypoint-initdb.d/01-init.sql
```

### View Real-time Logs
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
```

---

**Need help?** Check the documentation files or review the inline code comments.
