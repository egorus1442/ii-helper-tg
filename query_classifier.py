"""Query classifier to determine which AI model to use."""
import re
from enum import Enum
import aiohttp
from typing import Optional
import config


class QueryType(Enum):
    """Types of queries for routing to different models."""
    SEARCH = "search"  # Requires web search, factual information
    COMPLEX = "complex"  # Requires deep thinking, applied skills
    CASUAL = "casual"  # Simple conversation, casual chat


class QueryClassifier:
    """Classifies user queries to route to appropriate AI model using AI."""
    
    CLASSIFICATION_PROMPT = """Определи тип запроса пользователя и ответь ТОЛЬКО одним словом: search, complex или casual.

Типы запросов:
- search: Поиск информации в интернете, актуальные данные, новости, погода, факты, статистика
- complex: Написание кода, решение задач, математика, создание чего-либо, детальные объяснения, анализ
- casual: Обычный разговор, приветствия, простые вопросы, общение

Запрос пользователя: {query}

Ответь ТОЛЬКО одним словом (search/complex/casual):"""
    
    # Keywords for search queries
    SEARCH_KEYWORDS = [
        # Russian
        r'\bнайд[иу]',  # найди, найду
        r'\bпоищ[иу]',  # поищи
        r'\bссылк[ау]',  # ссылка, ссылку
        r'\bинформаци[юя]',  # информация, информацию
        r'\bкогда\b',  # когда
        r'\bгде\b',  # где
        r'\bсколько\b',  # сколько
        r'\bкто\s+(такой|такая)',  # кто такой/такая
        r'\bпочему\b',  # почему
        r'\bновост[иь]',  # новости
        r'\bпогод[ау]',  # погода, погоду
        r'\bстатистик[ау]',  # статистика
        r'\bисточник',  # источник
        r'\bданные',  # данные
        # English
        r'\bfind\b',
        r'\bsearch\b',
        r'\blink\b',
        r'\bwhen\b',
        r'\bwhere\b',
        r'\bhow many\b',
        r'\bwho is\b',
        r'\bwhat is\b',
        r'\bnews\b',
        r'\bweather\b',
        r'\bstatistics\b',
        r'\bsource\b',
        r'\bdata\b',
    ]
    
    # Keywords for complex queries
    COMPLEX_KEYWORDS = [
        # Russian
        r'\bнапиш[иу]',  # напиши
        r'\bсозда[йм]',  # создай
        r'\bразработа',  # разработай
        r'\bобъясни',  # объясни
        r'\bпроанализируй',  # проанализируй
        r'\bсравни',  # сравни
        r'\bрешить\b',  # решить
        r'\bреши\b',  # реши
        r'\bрассчита',  # рассчитай
        r'\bалгоритм',  # алгоритм
        r'\bкод',  # код
        r'\bпрограмм',  # программа, программирование
        r'\bпомог[иу]\s+(с|решить|разобраться)',  # помоги с
        r'\bкак\s+(сделать|решить|создать)',  # как сделать/решить/создать
        r'\bпошагов',  # пошагово
        r'\bинструкци',  # инструкция
        r'\bпривед[иу]\s+пример',  # приведи пример
        r'\bпокаж[иу]\s+пример',  # покажи пример
        # Math/Science keywords
        r'\bинтеграл',  # интеграл
        r'\bпроизводн',  # производная
        r'\bуравнение',  # уравнение
        r'\bформул[ауы]',  # формула, формулу, формулы
        r'\bтеорем[ауы]',  # теорема
        r'\bдоказательств',  # доказательство
        r'\bматематик',  # математика
        r'\bфизик',  # физика
        r'\bзадач[ауи]',  # задача, задачу, задачи
        r'\bвывод',  # вывод (формулы)
        r'\bвычисл',  # вычисли, вычислить
        # English
        r'\bwrite\b',
        r'\bcreate\b',
        r'\bdevelop\b',
        r'\bexplain\b',
        r'\banalyze\b',
        r'\bcompare\b',
        r'\bsolve\b',
        r'\bcalculate\b',
        r'\balgorithm\b',
        r'\bcode\b',
        r'\bprogram',
        r'\bhelp me (with|to)\b',
        r'\bhow to\b',
        r'\bstep by step\b',
        r'\binstructions\b',
        r'\bexample of\b',
        r'\bshow me\b',
        # Math/Science English
        r'\bintegral\b',
        r'\bderivative\b',
        r'\bequation\b',
        r'\bformula\b',
        r'\btheorem\b',
        r'\bproof\b',
        r'\bmath',
        r'\bphysics\b',
    ]
    
    @staticmethod
    async def classify_with_ai(text: str) -> QueryType:
        """
        Classify query using AI (fast Gemini model).
        
        Args:
            text: User message text
            
        Returns:
            QueryType enum
        """
        try:
            headers = {
                "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            }
            
            payload = {
                "model": config.GEMINI_MODEL,  # Gemini 2.5 Flash Lite for classification
                "messages": [
                    {"role": "user", "content": QueryClassifier.CLASSIFICATION_PROMPT.format(query=text)}
                ],
                "max_tokens": 10,
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{config.OPENROUTER_BASE_URL}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=5)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        result = data["choices"][0]["message"]["content"].strip().lower()
                        
                        if "search" in result:
                            return QueryType.SEARCH
                        elif "complex" in result:
                            return QueryType.COMPLEX
                        else:
                            return QueryType.CASUAL
        except Exception:
            # Fallback to rule-based if AI fails
            pass
        
        # Fallback to rule-based classification
        return QueryClassifier.classify(text)
    
    @staticmethod
    def classify(text: str) -> QueryType:
        """
        Classify query type based on message content.
        
        Args:
            text: User message text
            
        Returns:
            QueryType enum indicating which model should handle this
        """
        text_lower = text.lower()
        
        # IMPORTANT: Check for complex keywords FIRST
        # This ensures math/code tasks go to Claude even if they contain "найди"
        for pattern in QueryClassifier.COMPLEX_KEYWORDS:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return QueryType.COMPLEX
        
        # Then check for search keywords
        for pattern in QueryClassifier.SEARCH_KEYWORDS:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return QueryType.SEARCH
        
        # Check message length - very long messages likely need complex handling
        if len(text) > 500:
            return QueryType.COMPLEX
        
        # Default to casual chat
        return QueryType.CASUAL

