# Prompts Directory

This directory contains configurable prompt templates for the AI agent.

## Prompt Files

### sentence_generation_targeted.txt
Used when generating Chinese sentences based on user's historical errors.

**Variables:**
- `{error_types}` - Comma-separated list of error types to focus on

**Usage:** Generates targeted practice sentences for weak areas

### translation_evaluation.txt
Used for evaluating user's English translations.

**Variables:** None (system prompt)

**Usage:** Evaluates translations across 5 dimensions and returns JSON with scores, errors, and suggestions

## How to Edit Prompts

1. **Locate the prompt file** in this directory
2. **Edit the text** directly - no code changes needed
3. **Use variables** in curly braces: `{variable_name}`
4. **Restart the backend** for changes to take effect (prompts are cached in memory)

## Adding New Prompts

1. Create a new `.txt` file in this directory
2. Write your prompt template with variables in `{curly braces}`
3. In `agent.py`, use:
   ```python
   prompt_text = self.prompt_manager.load_prompt("your_prompt_name")
   # or with variables:
   prompt_text = self.prompt_manager.format_prompt("your_prompt_name", var1="value1")
   ```

## Prompt Best Practices

- **Keep prompts concise** - Long prompts may increase API costs
- **Be specific** - Clear instructions lead to better results
- **Use JSON format** - When expecting structured output
- **Include examples** - Help the LLM understand the expected format
- **Test thoroughly** - Verify prompts work with real data

## Prompt Variables Reference

| Variable | Used In | Description |
|----------|---------|-------------|
| `{error_types}` | sentence_generation_targeted.txt | Comma-separated list of user's common errors |

## Troubleshooting

**Prompt not found error?**
- Ensure filename matches exactly (case-sensitive)
- Verify file is in this `prompts/` directory
- Check file extension is `.txt`

**Variables not being replaced?**
- Ensure variable names are in `{curly braces}`
- Verify you're using `format_prompt()` not `load_prompt()` when passing variables
- Check variable names match what you're passing

**Changes not taking effect?**
- Restart the backend server
- Prompts are cached - use `prompt_manager.reload_cache()` to clear cache

## Example Usage

```python
from prompt_manager import get_prompt_manager

# Get global manager instance
pm = get_prompt_manager()

# Load a prompt
prompt = pm.load_prompt("sentence_generation_targeted")

# Load and format a prompt with variables
prompt = pm.format_prompt(
    "sentence_generation_targeted",
    error_types="preposition, tense, grammar"
)

# List all available prompts
prompts = pm.list_prompts()
print(prompts)  # ['sentence_generation_targeted', 'translation_evaluation']
```
