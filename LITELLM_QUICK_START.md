# LiteLLM Quick Setup (2 minutes)

## ✅ What's Done
- ✅ Backend migrated from OpenAI to **litellm**
- ✅ Default model: **Qwen (Alibaba)**
- ✅ Supports any LLM provider
- ✅ All prompts still externalized

## 🚀 Quick Setup

### Step 1: Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Configure Environment
```bash
nano .env
```

Update with Qwen API key:
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/english_agent
LLM_MODEL=qwen/qwen-turbo
LLM_API_KEY=sk-xxxxxxxx
LLM_TEMPERATURE=0.7
```

### Step 3: Restart Backend
```bash
docker-compose restart backend
```

## 💡 Common Tasks

### Use GPT-3.5 instead
```bash
LLM_MODEL=gpt-3.5-turbo
LLM_API_KEY=sk-your-openai-key
```

### Use Claude 3
```bash
LLM_MODEL=claude-3-sonnet-20240229
LLM_API_KEY=your-anthropic-key
```

### Adjust Temperature (0-1)
```bash
LLM_TEMPERATURE=0.5  # Lower = more deterministic
LLM_TEMPERATURE=0.9  # Higher = more creative
```

## 🔗 API Keys

- **Qwen**: https://dashscope.console.aliyun.com/
- **OpenAI**: https://platform.openai.com/api-keys
- **Anthropic**: https://console.anthropic.com/
- **Google**: https://aistudio.google.com/app/apikey

## 📚 Full Docs
See `LITELLM_MIGRATION.md` for complete documentation.

