#!/usr/bin/env python3
"""
Test script for LLM provider configuration and functionality.
Tests litellm setup, API key validation, and actual completion calls.
"""

import os
import asyncio
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

# Test configuration
def test_env_variables():
    """Test that all required environment variables are set."""
    print("=" * 60)
    print("Testing Environment Variables")
    print("=" * 60)
    
    # Force reload .env file
    load_dotenv(override=True)
    
    llm_model = os.getenv("LLM_MODEL")
    llm_api_key = os.getenv("LLM_API_KEY")
    llm_temperature = os.getenv("LLM_TEMPERATURE")
    
    print(f"LLM_MODEL: {llm_model}")
    print(f"LLM_API_KEY: {'*' * 10 if llm_api_key and llm_api_key != 'your_qwen_api_key_here' else 'NOT SET or placeholder'}")
    print(f"LLM_TEMPERATURE: {llm_temperature}")
    
    if not llm_model:
        print("❌ LLM_MODEL not set")
        return False
    
    if not llm_api_key or llm_api_key == "your_qwen_api_key_here":
        print("❌ LLM_API_KEY not set or is placeholder")
        return False
    
    if not llm_temperature:
        print("❌ LLM_TEMPERATURE not set")
        return False
    
    print("✅ All environment variables set correctly\n")
    return True


def test_litellm_import():
    """Test that litellm can be imported."""
    print("=" * 60)
    print("Testing litellm Import")
    print("=" * 60)
    
    try:
        import litellm
        print(f"✅ litellm imported successfully")
        print(f"   litellm version: {litellm.__version__ if hasattr(litellm, '__version__') else 'unknown'}\n")
        return True
    except ImportError as e:
        print(f"❌ Failed to import litellm: {e}\n")
        return False


async def test_simple_completion():
    """Test a simple completion call."""
    print("=" * 60)
    print("Testing Simple Completion")
    print("=" * 60)
    
    try:
        import litellm
        
        llm_model = os.getenv("LLM_MODEL", "dashscope/qwen-turbo")
        llm_api_key = os.getenv("LLM_API_KEY", "")
        llm_temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))
        
        print(f"Using model: {llm_model}")
        print(f"Temperature: {llm_temperature}")
        print(f"API Key: {'*' * 20 if llm_api_key else 'NOT SET'}")
        print(f"Sending test prompt...\n")
        
        # For DashScope, the litellm library may need specific configuration
        # Try using the api_key parameter or environment variables
        kwargs = {
            "model": llm_model,
            "messages": [
                {
                    "role": "user",
                    "content": "Say 'Hello, I am working!' and nothing else."
                }
            ],
            "temperature": llm_temperature
        }
        
        # For DashScope models, try setting the API key
        if "dashscope" in llm_model.lower():
            os.environ["DASHSCOPE_API_KEY"] = llm_api_key
            kwargs["api_key"] = llm_api_key
        else:
            kwargs["api_key"] = llm_api_key
        
        response = await asyncio.to_thread(
            litellm.completion,
            **kwargs
        )
        
        result = response.choices[0].message.content
        print(f"✅ Completion successful!")
        print(f"   Response: {result}\n")
        return True
        
    except Exception as e:
        print(f"❌ Completion failed: {str(e)}\n")
        print("\nDEBUG INFO:")
        print(f"  Model used: {llm_model}")
        print(f"  Error type: {type(e).__name__}")
        print(f"  API Key set: {bool(llm_api_key)}")
        print("\nNOTE: If you see 'LLM Provider NOT provided', it means litellm doesn't")
        print("recognize this provider. Check that:")
        print("  1. Your litellm version supports DashScope/Qwen")
        print("  2. Your API key is correct and from the right provider")
        print("  3. Consider upgrading: pip install --upgrade litellm")
        return False


async def test_chinese_sentence_generation():
    """Test generating a Chinese sentence."""
    print("=" * 60)
    print("Testing Chinese Sentence Generation")
    print("=" * 60)
    
    try:
        import litellm
        
        llm_model = os.getenv("LLM_MODEL", "dashscope/qwen-turbo")
        llm_api_key = os.getenv("LLM_API_KEY", "")
        llm_temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))
        
        print(f"Using model: {llm_model}")
        print(f"Sending Chinese sentence generation prompt...\n")
        
        # For DashScope/Qwen, set the API key in environment
        if "dashscope" in llm_model.lower() and llm_api_key:
            os.environ["DASHSCOPE_API_KEY"] = llm_api_key
        
        response = await asyncio.to_thread(
            litellm.completion,
            model=llm_model,
            messages=[
                {
                    "role": "user",
                    "content": "Generate one simple beginner-friendly Chinese sentence suitable for language learning. Return only the sentence, nothing else."
                }
            ],
            api_key=llm_api_key if not "dashscope" in llm_model.lower() else None,
            temperature=llm_temperature
        )
        
        result = response.choices[0].message.content
        print(f"✅ Chinese sentence generation successful!")
        print(f"   Sentence: {result}\n")
        return True
        
    except Exception as e:
        print(f"❌ Chinese sentence generation failed: {str(e)}\n")
        import traceback
        traceback.print_exc()
        return False


async def test_translation_evaluation():
    """Test evaluating a translation."""
    print("=" * 60)
    print("Testing Translation Evaluation")
    print("=" * 60)
    
    try:
        import litellm
        import json
        
        llm_model = os.getenv("LLM_MODEL", "dashscope/qwen-turbo")
        llm_api_key = os.getenv("LLM_API_KEY", "")
        llm_temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))
        
        print(f"Using model: {llm_model}")
        print(f"Evaluating sample translation...\n")
        
        # For DashScope/Qwen, set the API key in environment
        if "dashscope" in llm_model.lower() and llm_api_key:
            os.environ["DASHSCOPE_API_KEY"] = llm_api_key
        
        chinese_sentence = "今天天气很好。"
        user_translation = "Today the weather is very good."
        
        prompt = f"""Evaluate the following English translation of a Chinese sentence.
Chinese sentence: {chinese_sentence}
User's translation: {user_translation}

Provide a JSON response with these fields:
- accuracy (0-100): How accurate is the translation
- fluency (0-100): How natural does the English sound
- overall (0-100): Overall quality score

Respond with ONLY valid JSON, no other text."""
        
        response = await asyncio.to_thread(
            litellm.completion,
            model=llm_model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            api_key=llm_api_key if not "dashscope" in llm_model.lower() else None,
            temperature=llm_temperature
        )
        
        result = response.choices[0].message.content
        print(f"✅ Translation evaluation successful!")
        print(f"   Response: {result}\n")
        
        try:
            scores = json.loads(result)
            print(f"   Parsed scores:")
            print(f"   - Accuracy: {scores.get('accuracy', 'N/A')}")
            print(f"   - Fluency: {scores.get('fluency', 'N/A')}")
            print(f"   - Overall: {scores.get('overall', 'N/A')}\n")
        except json.JSONDecodeError:
            print(f"   (Note: Response is not valid JSON, but request was successful)\n")
        
        return True
        
    except Exception as e:
        print(f"❌ Translation evaluation failed: {str(e)}\n")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("LLM Provider Test Suite")
    print("=" * 60 + "\n")
    
    results = {}
    
    # Test 1: Environment variables
    results["Environment Variables"] = test_env_variables()
    
    # Test 2: litellm import
    results["litellm Import"] = test_litellm_import()
    
    # Test 3: Simple completion
    if results["litellm Import"]:
        results["Simple Completion"] = await test_simple_completion()
    else:
        results["Simple Completion"] = False
    
    # Test 4: Chinese sentence generation
    if results["Simple Completion"]:
        results["Chinese Sentence Generation"] = await test_chinese_sentence_generation()
    else:
        results["Chinese Sentence Generation"] = False
    
    # Test 5: Translation evaluation
    if results["Simple Completion"]:
        results["Translation Evaluation"] = await test_translation_evaluation()
    else:
        results["Translation Evaluation"] = False
    
    # Summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! LLM provider is working correctly.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Check the errors above.")
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
