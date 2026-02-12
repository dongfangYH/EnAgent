import os
from pathlib import Path
from typing import Dict, Optional

class PromptManager:
    """Manages loading and formatting prompts from text files."""
    
    def __init__(self, prompts_dir: Optional[str] = None):
        """
        Initialize PromptManager.
        
        Args:
            prompts_dir: Directory containing prompt files. 
                        Defaults to ./prompts relative to this file.
        """
        if prompts_dir is None:
            prompts_dir = os.path.join(os.path.dirname(__file__), "prompts")
        
        self.prompts_dir = Path(prompts_dir)
        self._cache: Dict[str, str] = {}
    
    def load_prompt(self, prompt_name: str) -> str:
        """
        Load a prompt from a text file.
        
        Args:
            prompt_name: Name of the prompt file (without .txt extension)
            
        Returns:
            The prompt text content
            
        Raises:
            FileNotFoundError: If prompt file doesn't exist
        """
        # Check cache first
        if prompt_name in self._cache:
            return self._cache[prompt_name]
        
        prompt_path = self.prompts_dir / f"{prompt_name}.txt"
        
        if not prompt_path.exists():
            raise FileNotFoundError(
                f"Prompt file not found: {prompt_path}. "
                f"Ensure '{prompt_name}.txt' exists in {self.prompts_dir}"
            )
        
        with open(prompt_path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        
        # Cache for future use
        self._cache[prompt_name] = content
        return content
    
    def format_prompt(self, prompt_name: str, **kwargs) -> str:
        """
        Load and format a prompt with variables.
        
        Args:
            prompt_name: Name of the prompt file
            **kwargs: Variables to format into the prompt
            
        Returns:
            Formatted prompt text
        """
        prompt = self.load_prompt(prompt_name)
        return prompt.format(**kwargs)
    
    def list_prompts(self) -> list:
        """List all available prompt files."""
        if not self.prompts_dir.exists():
            return []
        
        return [
            f.stem for f in self.prompts_dir.glob("*.txt")
        ]
    
    def reload_cache(self):
        """Clear the prompt cache (useful for dynamic updates)."""
        self._cache.clear()


# Global instance
_prompt_manager: Optional[PromptManager] = None

def get_prompt_manager(prompts_dir: Optional[str] = None) -> PromptManager:
    """Get or create the global PromptManager instance."""
    global _prompt_manager
    if _prompt_manager is None:
        _prompt_manager = PromptManager(prompts_dir)
    return _prompt_manager
