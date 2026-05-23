from src.config import settings
from src.logger import get_logger

logger = get_logger(__name__)

def run_agent() -> None:
    """
    Main entry point for the Mini Agent.
    """
    logger.info("Initializing Mini AI Agent...")
    logger.info(f"Using LLM Model: {settings.openai_model}")
    logger.info(f"OpenAI Base URL: {settings.openai_base_url}")
    
    # We will add LLM API calls here in the next lessons
    logger.info("Agent is ready!")

if __name__ == "__main__":
    run_agent()