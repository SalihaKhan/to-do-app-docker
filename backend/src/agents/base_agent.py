import os
from typing import Dict, Any, List
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class BaseAgent:
    """
    Base agent class that provides common functionality for AI agents.
    This class handles the connection to the LLM provider (Cohere via OpenAI-compatible interface).
    """
    
    def __init__(self, api_key: str = None):
        # Use Cohere API key from environment or parameter
        self.api_key = api_key or os.getenv("COHERE_API_KEY")
        if not self.api_key:
            raise ValueError("COHERE_API_KEY environment variable is required")
        
        # Initialize client - using OpenAI-compatible interface for Cohere
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.cohere.ai/v1"  # Cohere's OpenAI-compatible endpoint
        )
        
        # Use a suitable Cohere model that supports tool calling
        self.model = "command-r-plus"  # Cohere's most capable model
        
    def format_tools_for_llm(self, tools: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Format tools in the way the LLM expects them.
        This method can be overridden by subclasses if needed.
        """
        return tools
    
    def call_llm(self, messages: List[Dict[str, str]], tools: List[Dict[str, Any]] = None, 
                 tool_choice: str = None) -> Any:
        """
        Call the LLM with messages and optional tools.
        """
        params = {
            "model": self.model,
            "messages": messages
        }
        
        if tools:
            params["tools"] = self.format_tools_for_llm(tools)
            
        if tool_choice:
            params["tool_choice"] = tool_choice
            
        response = self.client.chat.completions.create(**params)
        return response
    
    def extract_response_content(self, response) -> str:
        """
        Extract the content from the LLM response.
        """
        return response.choices[0].message.content
    
    def extract_tool_calls(self, response) -> List[Dict[str, Any]]:
        """
        Extract tool calls from the LLM response.
        """
        message = response.choices[0].message
        if hasattr(message, 'tool_calls') and message.tool_calls:
            tool_calls = []
            for tool_call in message.tool_calls:
                tool_calls.append({
                    "id": tool_call.id,
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments
                    },
                    "type": tool_call.type
                })
            return tool_calls
        return []