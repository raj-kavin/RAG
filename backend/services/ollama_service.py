from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class OllamaService:
    def __init__(self):
        # Get OpenAI API key from environment variable
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables. Please set it in .env file.")
        
        # Initialize OpenAI client (using OpenAI's official API, not Ollama)
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-3.5-turbo"  # Default OpenAI model, can be changed to gpt-4 or others
    
    async def chat_completion(self, messages: list, stream: bool = False):
        """Get chat completion from OpenAI"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=stream
            )
            
            if stream:
                return response
            else:
                return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"Error calling OpenAI: {str(e)}")

