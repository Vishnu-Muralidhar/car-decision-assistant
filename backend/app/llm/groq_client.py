import logging
import httpx
from app.llm.base_client import LLMClient

logger = logging.getLogger(__name__)

class GroqClient(LLMClient):
    """
    Concrete implementation of LLMClient using HTTPX to fetch completions from the Groq API.
    Decoupled from heavy SDKs to preserve memory footprint on host environment.
    """
    def __init__(self, api_key: str, model: str) -> None:
        self.api_key = api_key
        self.model = model
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"

    async def generate_text(self, system_prompt: str, user_prompt: str, timeout: float = 10.0) -> str:
        """
        Submits prompt request to Groq API and returns completion output.
        """
        # Guardrail: Instant fallback if key is missing or is the default placeholder value
        if not self.api_key or "placeholder" in self.api_key.lower():
            logger.warning("Groq API key is missing or configured as placeholder. Triggering fallback.")
            raise ValueError("Invalid Groq API key configuration.")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.2,
            "max_tokens": 200
        }

        # Use async HTTPX client to query Groq
        async with httpx.AsyncClient(timeout=timeout) as client:
            try:
                response = await client.post(self.api_url, headers=headers, json=payload)
                
                if response.status_code == 429:
                    logger.error("Groq API rate limit (HTTP 429) hit.")
                    raise HTTPException(status_code=429, detail="Rate limit reached.")
                
                response.raise_for_status()
                data = response.json()
                content = data["choices"][0]["message"]["content"]
                return content.strip()
                
            except httpx.HTTPStatusError as e:
                logger.error(f"Groq API HTTP error: {e.response.status_code} - {e.response.text}")
                raise
            except httpx.RequestError as e:
                logger.error(f"Groq API connection request failed: {e}")
                raise
