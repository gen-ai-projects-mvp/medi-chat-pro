from langchain.chat_models import init_chat_model
from typing import Optional, Any
import os


API_KEY = None
MODEL_PROVIDER = "openai"
MODEL = "gpt-4.1-mini"
TEMPERATURE = 0.7

def get_chat_model(api_key: Optional[str] = None) -> Any:
    """Initialize and return a chat model with proper configuration."""

    # Set API key from parameter or environment
    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
    elif not os.environ.get("OPENAI_API_KEY"):
        raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass api_key parameter.")
    try:
        return init_chat_model(MODEL, model_provider=MODEL_PROVIDER, temperature=TEMPERATURE)
    except Exception as e:
        raise ValueError(f"Failed to initialize chat model: {e}")

def ask_chat_model(chat_model, prompt: str):
    response = chat_model.invoke(prompt)
    return response.content 

