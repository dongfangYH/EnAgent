#!/usr/bin/env python3
"""
Check which LLM models are available in litellm
"""

import os
from dotenv import load_dotenv

load_dotenv(override=True)

# List of model formats to test
test_models = [
    "qwen-turbo",
    "dashscope/qwen-turbo", 
    "dashscope/qwen-plus",
    "gpt-3.5-turbo",
    "claude-3-sonnet-20240229",
    "gemini-pro",
]

print("=" * 60)
print("Testing litellm model format recognition")
print("=" * 60)

try:
    import litellm
    
    # Try to access model list
    print("\nChecking litellm model providers:")
    
    # Get supported models
    from litellm.main import get_llm_provider
    
    for model in test_models:
        try:
            # This will validate if the model format is recognized
            provider_info = get_llm_provider(model)
            print(f"✅ {model:30} -> Provider: {provider_info[1]}")
        except Exception as e:
            error_msg = str(e)
            if "LLM Provider NOT provided" in error_msg:
                print(f"❌ {model:30} -> NOT RECOGNIZED")
            else:
                print(f"⚠️  {model:30} -> {error_msg[:50]}")
    
    print("\n" + "=" * 60)
    print("Recommendation for Qwen models:")
    print("=" * 60)
    print("""
Qwen models with litellm require:
1. Provider format: dashscope/qwen-model-name (requires DashScope API key)
2. Alternative: Use a well-supported model like gpt-3.5-turbo or claude

If you want to use Qwen, ensure:
- You have a DashScope account
- Set LLM_API_KEY to your DashScope API key
- Use format: dashscope/qwen-turbo or dashscope/qwen-plus
    """)
    
except ImportError as e:
    print(f"Error: Could not import litellm: {e}")
