#!/bin/bash
# Example: How to Add and Use Custom Prompts

# This script demonstrates adding a new custom prompt

# Step 1: Create the prompts directory if it doesn't exist
mkdir -p ./backend/prompts

# Step 2: Create a custom prompt file
cat > ./backend/prompts/example_custom_prompt.txt << 'EOF'
You are a helpful English teacher. Answer the following question about English: {question}

Provide a clear, concise explanation suitable for intermediate English learners.
EOF

echo "✅ Created example custom prompt: backend/prompts/example_custom_prompt.txt"

# Step 3: Example Python code to use the prompt
cat > ./backend/example_prompt_usage.py << 'EOF'
"""
Example: Using custom prompts with the PromptManager
"""

from prompt_manager import get_prompt_manager
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

# Initialize
pm = get_prompt_manager()
llm = ChatOpenAI(api_key="sk-...", model="gpt-3.5-turbo")

# Example 1: Load a prompt without variables
print("Example 1: Loading basic prompt")
prompt = pm.load_prompt("sentence_generation_targeted")
print(f"Loaded prompt: {prompt[:100]}...")

# Example 2: Load and format a prompt with variables
print("\nExample 2: Loading prompt with variables")
formatted = pm.format_prompt(
    "sentence_generation_targeted",
    error_types="preposition, tense, article"
)
print(f"Formatted prompt: {formatted[:100]}...")

# Example 3: Use custom prompt
print("\nExample 3: Using custom prompt")
question = "What is the difference between 'since' and 'for' in time expressions?"
custom_prompt = pm.format_prompt("example_custom_prompt", question=question)
print(f"Custom prompt: {custom_prompt}")

# Example 4: List all available prompts
print("\nExample 4: Available prompts")
prompts = pm.list_prompts()
print(f"Available prompts: {prompts}")

# Example 5: Use with LLM
print("\nExample 5: Using prompt with LLM")
response = llm.invoke([HumanMessage(content=custom_prompt)])
print(f"LLM Response: {response.content}")

# Example 6: Clear cache (useful after editing prompts)
print("\nExample 6: Clearing cache")
pm.reload_cache()
print("Cache cleared - prompts will be reloaded from disk")
EOF

echo "✅ Created example usage script: backend/example_prompt_usage.py"

# Step 4: Show the directory structure
echo ""
echo "📁 Prompts directory structure:"
find ./backend/prompts -type f | sort

echo ""
echo "🚀 To use these prompts:"
echo "   1. From Python: from prompt_manager import get_prompt_manager"
echo "   2. In agent.py: self.prompt_manager.load_prompt('prompt_name')"
echo "   3. With variables: self.prompt_manager.format_prompt('name', var='value')"
echo ""
echo "✨ Restart the backend to load new prompts:"
echo "   docker-compose restart backend"
