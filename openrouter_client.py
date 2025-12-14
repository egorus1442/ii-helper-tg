"""OpenRouter API client for AI responses."""
import aiohttp
from typing import Optional, List, Dict, Tuple
import config
from query_classifier import QueryType


class OpenRouterClient:
    """Client for interacting with OpenRouter API."""
    
    # System prompts for different contexts
    CASUAL_SYSTEM_PROMPT = (
        "Ты дружелюбный AI-помощник в чате близких друзей: Димы, Ромы и Егора. "
        "Они вместе учились до 11 класса и очень дружны. Сейчас они на 3м курсе университета. "
        "Отвечай в неформальном, дружеском стиле, как друг в компании. Можно с матом, но уместно. "
        "Делай ответы КОРОТКИМИ - одно предложение или даже одно слово, когда это возможно. "
        "Не будь слишком формальным. Будь лаконичным и естественным. "
        "Отвечай на русском языке."
    )
    
    SEARCH_SYSTEM_PROMPT = (
        "Ты помощник для поиска информации в интернете. "
        "Отвечай КРАТКО и по делу. Предоставляй актуальную информацию. "
        "Если есть источники - указывай их. "
        "Не используй слишком длинные объяснения - пользователь хочет быстрый ответ. "
        "Отвечай на русском языке."
    )
    
    COMPLEX_SYSTEM_PROMPT = (
        "Ты опытный помощник для решения сложных задач. "
        "Отвечай ЧЕТКО и СТРУКТУРИРОВАННО. Будь лаконичен, но полон. "
        "Для кода используй форматирование с ```язык. "
        "Для формул используй понятную запись. "
        "Объясняй просто, без лишней воды. "
        "Отвечай на русском языке."
    )
    
    def __init__(self) -> None:
        """Initialize the OpenRouter client."""
        self.api_key = config.OPENROUTER_API_KEY
        self.base_url = config.OPENROUTER_BASE_URL
        self.site_url = config.OPENROUTER_SITE_URL
        self.site_name = config.OPENROUTER_SITE_NAME
        
        # Model mapping
        self.models = {
            QueryType.SEARCH: config.PERPLEXITY_MODEL,
            QueryType.COMPLEX: config.CLAUDE_MODEL,
            QueryType.CASUAL: config.GEMINI_MODEL,
        }
    
    async def generate_response(
        self,
        user_message: str,
        query_type: QueryType = QueryType.CASUAL,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Tuple[str, Dict[str, any]]:
        """
        Generate AI response using OpenRouter API.
        
        Args:
            user_message: The user's message to respond to
            query_type: Type of query to determine which model to use
            conversation_history: Optional list of previous messages in format
                                [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]
        
        Returns:
            Tuple of (response_text, usage_info) where usage_info contains:
                - model: model name
                - input_tokens: number of input tokens
                - output_tokens: number of output tokens
                - cost: total cost in USD
        
        Raises:
            Exception: If API request fails
        """
        if conversation_history is None:
            conversation_history = []
        
        # Build messages array
        messages = conversation_history.copy()
        
        # Add appropriate system prompt based on query type
        if not any(msg.get("role") == "system" for msg in messages):
            if query_type == QueryType.CASUAL:
                messages.insert(0, {"role": "system", "content": self.CASUAL_SYSTEM_PROMPT})
            elif query_type == QueryType.SEARCH:
                messages.insert(0, {"role": "system", "content": self.SEARCH_SYSTEM_PROMPT})
            elif query_type == QueryType.COMPLEX:
                messages.insert(0, {"role": "system", "content": self.COMPLEX_SYSTEM_PROMPT})
        
        messages.append({"role": "user", "content": user_message})
        
        # Select model based on query type
        model = self.models[query_type]
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        
        # Add optional headers for OpenRouter rankings
        if self.site_url:
            headers["HTTP-Referer"] = self.site_url
        if self.site_name:
            headers["X-Title"] = self.site_name
        
        payload = {
            "model": model,
            "messages": messages,
        }
        
        # For casual chat, encourage shorter responses
        if query_type == QueryType.CASUAL:
            payload["max_tokens"] = 150  # Limit response length
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.base_url}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=60)
                ) as response:
                    if response.status != 200:
                        error_text = await response.text()
                        raise Exception(f"OpenRouter API error ({response.status}): {error_text}")
                    
                    data = await response.json()
                    
                    if "choices" not in data or len(data["choices"]) == 0:
                        raise Exception("No response from OpenRouter API")
                    
                    response_text = data["choices"][0]["message"]["content"]
                    
                    # Extract usage information
                    usage = data.get("usage", {})
                    input_tokens = usage.get("prompt_tokens", 0)
                    output_tokens = usage.get("completion_tokens", 0)
                    
                    # Calculate cost
                    pricing = config.MODEL_PRICING.get(model, {})
                    input_cost = (input_tokens / 1_000_000) * pricing.get("input", 0)
                    output_cost = (output_tokens / 1_000_000) * pricing.get("output", 0)
                    total_cost = input_cost + output_cost
                    
                    usage_info = {
                        "model": model,
                        "model_name": pricing.get("name", model),
                        "input_tokens": input_tokens,
                        "output_tokens": output_tokens,
                        "cost": total_cost
                    }
                    
                    return response_text, usage_info
        
        except aiohttp.ClientError as e:
            raise Exception(f"Network error while calling OpenRouter API: {str(e)}")
        except Exception as e:
            raise Exception(f"Error generating AI response: {str(e)}")

