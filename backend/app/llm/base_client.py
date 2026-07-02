from abc import ABC, abstractmethod

class LLMClient(ABC):
    """
    Abstract Base Class defining the contract for LLM provider clients.
    Ensures business logic is decoupled from specific model providers.
    """
    
    @abstractmethod
    async def generate_text(self, system_prompt: str, user_prompt: str, timeout: float = 10.0) -> str:
        """
        Executes a prompt generation request to the configured LLM provider.
        
        Args:
            system_prompt: Guiding rules and constraints for the model.
            user_prompt: Structured input data to format.
            timeout: Execution timeout limit in seconds.
            
        Returns:
            The raw text response from the model.
            
        Raises:
            Exception: If provider fails or timeouts.
        """
        pass
