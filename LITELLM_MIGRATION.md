# LiteLLM Migration Guide

## Overview

The English Learning Agent has been migrated from OpenAI's ChatOpenAI to **litellm**, allowing you to use any LLM provider with a single configuration change. The default model is now **Qwen (Alibaba)**.

---

## What Changed

### Before (OpenAI Only)
```python
from langchain.chat_models import ChatOpenAI

self.llm = ChatOpenAI(
    api_key=openai_api_key,
    model="gpt-3.5-turbo",
    temperature=0.7
)
```

### After (LiteLLM - Any Provider)
```python
import litellm

response = litellm.completion(
    model=self.model,  # "qwen/qwen-turbo" by default
    messages=[...],
    temperature=self.temperature
)
```

---

## Configuration

### Environment Variables

Update your `.env` file:

```bash
# Old (REMOVED)
# OPENAI_API_KEY=sk-...

# New
LLM_MODEL=qwen/qwen-turbo
LLM_API_KEY=your_qwen_api_key_here
LLM_TEMPERATURE=0.7
DATABASE_URL=postgresql://user:password@localhost:5432/english_agent
```

### Supported Models

You can use any LLM by changing `LLM_MODEL`:

| Provider | Model | API Key |
|----------|-------|---------|
| **Qwen (Default)** | `qwen/qwen-turbo` | Qwen API key |
| OpenAI | `gpt-3.5-turbo` | OpenAI API key |
| Anthropic | `claude-3-sonnet-20240229` | Anthropic API key |
| Google | `gemini-pro` | Google API key |
| Llama | `llama2-70b` | Together API key |
| Mistral | `mistral-medium` | Mistral API key |

---

## Getting API Keys

### Qwen (Default)
1. Go to [Qwen Dashboard](https://dashscope.console.aliyun.com/)
2. Sign up/login with Alibaba account
3. Create API key
4. Set `LLM_API_KEY` to your key

### OpenAI Alternative
1. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Create new API key
3. Change `LLM_MODEL=gpt-3.5-turbo`
4. Set `LLM_API_KEY` to your OpenAI key

### Other Providers
See [litellm documentation](https://docs.litellm.ai/docs/providers) for setup instructions.

---

## Installation & Setup

### 1. Update Dependencies
```bash
cd backend
pip install -r requirements.txt
```

This installs litellm (v1.3.0) instead of openai/langchain-openai.

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with your API key
nano .env
```

Example:
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/english_agent
LLM_MODEL=qwen/qwen-turbo
LLM_API_KEY=sk-xxxxxxxx
LLM_TEMPERATURE=0.7
```

### 3. Restart Backend
```bash
docker-compose restart backend
# or
uvicorn main:app --reload
```

---

## Code Changes

### Updated Files

#### `backend/requirements.txt`
- Removed: `langchain-openai==0.0.5`, `openai==1.3.6`
- Added: `litellm==1.3.0`

#### `backend/agent.py`
- Removed: `from langchain.chat_models import ChatOpenAI`
- Added: `import litellm`
- Updated `__init__`: Now takes `model_config` dict instead of `openai_api_key`
- Updated methods: Use `litellm.completion()` instead of `self.llm.invoke()`

#### `backend/main.py`
- Removed: `OPENAI_API_KEY` env var
- Added: `LLM_MODEL`, `LLM_API_KEY`, `LLM_TEMPERATURE` env vars
- Updated agent initialization with litellm config dict

#### `backend/.env.example`
- Updated with new litellm configuration

---

## API Compatibility

### LiteLLM Response Format
```python
response = litellm.completion(...)

# Access the response:
content = response.choices[0].message.content
```

### Prompts Still Externalized
All prompts remain in `backend/prompts/`:
- `sentence_generation_targeted.txt`
- `translation_evaluation.txt`

Configuration via PromptManager is unchanged.

---

## Features

✅ **Multi-Provider Support** - Use any LLM via single config change
✅ **Drop-in Replacement** - No code logic changes needed
✅ **Qwen Default** - Alibaba's Qwen model as default
✅ **Configurable** - Change model, API key, temperature via env vars
✅ **Error Handling** - Graceful fallbacks for failures
✅ **Prompt Management** - External prompts still work perfectly
✅ **Cost Optimization** - Use cheaper models if desired
✅ **Vendor Lock-in Prevention** - Easy to switch providers anytime

---

## Switching Models

### Switch to GPT-4
```bash
LLM_MODEL=gpt-4
LLM_API_KEY=sk-your-openai-key
```

### Switch to Claude 3
```bash
LLM_MODEL=claude-3-sonnet-20240229
LLM_API_KEY=your-anthropic-key
```

### Switch Back to GPT-3.5
```bash
LLM_MODEL=gpt-3.5-turbo
LLM_API_KEY=sk-your-openai-key
```

Then restart: `docker-compose restart backend`

---

## Troubleshooting

### Issue: "Model not found"
**Solution**: Verify `LLM_MODEL` format is correct and matches provider naming.

### Issue: "API key invalid"
**Solution**: 
- Check `LLM_API_KEY` value in `.env`
- Verify key is correct from provider's dashboard
- Ensure no extra spaces in `.env`

### Issue: "Connection error"
**Solution**:
- Check internet connection
- Verify provider API is not down
- Check if proxy is needed

### Issue: "JSON decode error"
**Solution**: Some models may not return JSON. Check prompt format and model compatibility.

---

## Docker Compose Update

If using Docker, ensure `backend/requirements.txt` is rebuilt:

```bash
# Rebuild with new dependencies
docker-compose build backend

# Restart service
docker-compose up -d backend
```

---

## Rollback to OpenAI (If Needed)

If you need to revert to OpenAI:

1. Change `.env`:
```bash
LLM_MODEL=gpt-3.5-turbo
LLM_API_KEY=sk-your-openai-key
```

2. No code changes needed - litellm handles it!

Or go back to git commit before migration.

---

## Performance Notes

- **Qwen**: Fast, cost-effective, good for English teaching
- **GPT-3.5**: More expensive, slightly better quality
- **Claude 3**: Best quality, most expensive
- **Gemini**: Good balance of cost and quality

Choose based on your budget and quality requirements.

---

## Next Steps

1. ✅ Update `.env` with LLM configuration
2. ✅ Install dependencies: `pip install -r requirements.txt`
3. ✅ Restart backend: `docker-compose restart backend`
4. ✅ Test with API endpoint
5. ✅ Monitor costs in provider's dashboard

---

## Support

For litellm issues: https://github.com/BerriAI/litellm
For Qwen API: https://dashscope.console.aliyun.com/

