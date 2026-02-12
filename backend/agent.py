import json
from typing import Dict, List, Any
import os
import litellm
import re
from database_service import DatabaseService
from prompt_manager import get_prompt_manager

class SentenceMakingAgent:
    def __init__(self, db_service: DatabaseService, model_config: Dict[str, str] = None):
        self.db_service = db_service
        self.prompt_manager = get_prompt_manager()
        
        # Set litellm model configuration
        if model_config is None:
            model_config = {}
        
        self.model = model_config.get("model", "dashscope/qwen-plus")
        self.api_key = model_config.get("api_key", "")
        self.temperature = float(model_config.get("temperature", 0.7))
        
        # Configure litellm with API key if provided
        if self.api_key:
            if "qwen" in self.model.lower() or "dashscope" in self.model.lower():
                # Set DashScope API key in environment
                os.environ["DASHSCOPE_API_KEY"] = self.api_key
                litellm.api_key = self.api_key
    
    async def _call_llm(self, messages: List[Dict[str, str]]) -> str:
        """
        Call LLM with proper error handling for DashScope.
        """
        try:
            # If using DashScope, try direct SDK first
            if "dashscope" in self.model.lower():
                return await self._call_dashscope(messages)
            else:
                # Use litellm for other providers
                return await self._call_litellm(messages)
        except Exception as e:
            print(f"LLM call failed: {e}")
            raise
    
    async def _call_dashscope(self, messages: List[Dict[str, str]]) -> str:
        """
        Call DashScope API directly using the dashscope SDK.
        """
        try:
            from dashscope import Generation
            import asyncio
            
            # Convert messages to content string
            content = ""
            for msg in messages:
                if msg["role"] == "system":
                    content = msg["content"]  # Use system message as context
                elif msg["role"] == "user":
                    content = msg["content"]
            
            def sync_call():
                response = Generation.call(
                    model="qwen-turbo",  # Use the actual model name
                    messages=[
                        {"role": msg["role"], "content": msg["content"]}
                        for msg in messages
                    ],
                    api_key=self.api_key,
                    temperature=self.temperature
                )
                return response
            
            # Run sync call in thread pool
            import asyncio
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(None, sync_call)
            
            if response.status_code == 200:
                return response.output.text
            else:
                raise Exception(f"DashScope API error: {response.message}")
        except ImportError:
            # Fall back to litellm if dashscope SDK not available
            return await self._call_litellm(messages)
    
    async def _call_litellm(self, messages: List[Dict[str, str]]) -> str:
        """
        Call LLM through litellm library.
        """
        import asyncio
        loop = asyncio.get_event_loop()
        
        def sync_call():
            response = litellm.completion(
                model=self.model,
                messages=messages,
                api_key=self.api_key if "dashscope" not in self.model.lower() else None,
                temperature=self.temperature
            )
            return response.choices[0].message.content.strip()
        
        return await loop.run_in_executor(None, sync_call)
    
    def _extract_sentence(self, text: str) -> str:
        """
        Extract the first Chinese sentence from the text.
        Removes any explanations, analysis, or extra content.
        """
        # Remove everything after common Chinese punctuation marks that indicate explanations
        lines = text.split('\n')
        
        # Get the first non-empty line
        for line in lines:
            line = line.strip()
            if line:
                # Remove any ** markdown formatting
                line = re.sub(r'\*\*[^*]*\*\*', '', line)
                # Remove any trailing explanation markers
                if any(marker in line for marker in ['【', '：', '错误', '说明', '注', '备注', '解释']):
                    # This line might contain explanation, skip it
                    continue
                # If the line contains Chinese characters and sentences, take it
                if re.search(r'[\u4e00-\u9fff]', line):
                    # Take only the first sentence (up to。！？ marks)
                    match = re.search(r'^(.+?[。！？])', line)
                    if match:
                        return match.group(1)
                    else:
                        # No punctuation found, return the whole line if it looks like a sentence
                        if len(line) > 5:
                            return line
        
        # Fallback to returning the original text
        return text.strip()
    
    async def generate_sentence(self, user_id: int) -> str:
        """
        Generate a Chinese sentence for the user using LLM.
        If user has historical errors, generate a sentence targeting those errors.
        Otherwise, generate a beginner-friendly Chinese sentence.
        """
        # Try to get target areas from user's error history
        error_history = self.db_service.get_user_error_summary(user_id, limit=5)
        
        if error_history:
            # Generate targeted sentence based on error history
            error_types = [e["error_type"] for e in error_history]
            
            # Load prompt from file
            system_prompt = self.prompt_manager.format_prompt(
                "sentence_generation_targeted",
                error_types=", ".join(error_types)
            )
            
            try:
                response_text = await self._call_llm([
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": "Generate one Chinese sentence to help practice these error types."}
                ])
                # Extract only the Chinese sentence (first line, remove any extra text)
                sentence = self._extract_sentence(response_text)
                return sentence
            except Exception as e:
                print(f"Error generating targeted sentence: {e}")
                # Fallback: generate a general Chinese sentence
                return await self._generate_general_sentence()
        else:
            # Generate a general beginner-friendly sentence for new users
            return await self._generate_general_sentence()
    
    async def _generate_general_sentence(self) -> str:
        """
        Generate a general beginner-friendly Chinese sentence using LLM.
        """
        try:
            response_text = await self._call_llm([
                {"role": "system", "content": "You are a Chinese language teacher. Generate one simple, beginner-friendly Chinese sentence suitable for English learners to translate. The sentence should be grammatically correct, use common vocabulary, and be about everyday topics. Only output the Chinese sentence, nothing else."},
                {"role": "user", "content": "Generate a Chinese sentence for beginners to practice translation."}
            ])
            # Extract only the sentence from the response
            sentence = self._extract_sentence(response_text)
            return sentence
        except Exception as e:
            print(f"Error generating general sentence: {e}")
            # Ultimate fallback - a simple sentence
            return "今天天气很好。"
    async def evaluate_translation(self, user_id: int, chinese_sentence: str, user_english: str) -> Dict[str, Any]:
        """
        Evaluate user's English translation and provide feedback.
        Returns scores for each dimension, errors, suggestions, and a better translation.
        """
        # Load prompt from file
        system_prompt = self.prompt_manager.load_prompt("translation_evaluation")
        
        try:
            response = litellm.completion(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"""Chinese sentence: {chinese_sentence}
User's English translation: {user_english}

Please evaluate this translation."""}
                ],
                temperature=self.temperature
            )
            result = json.loads(response.choices[0].message.content)
            
            # Calculate total score
            total_score = sum(result["scores"].values())
            
            return {
                "scores": result["scores"],
                "errors": result["errors"],
                "suggestions": result["suggestions"],
                "better_english": result["better_english"],
                "total_score": total_score
            }
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Error parsing evaluation response: {e}")
            # Return default evaluation
            return {
                "scores": {
                    "grammar": 10,
                    "vocabulary": 10,
                    "accuracy": 10,
                    "fluency": 10,
                    "completeness": 10
                },
                "errors": [{"type": "unknown", "description": "Unable to evaluate"}],
                "suggestions": ["Please try again"],
                "better_english": user_english,
                "total_score": 50
            }
