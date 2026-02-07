import os
from typing import Dict, Any, List
from openai import OpenAI
from dotenv import load_dotenv
from .base_agent import BaseAgent

load_dotenv()

class CohereAdapter(BaseAgent):
    """
    Adapter class that implements the Cohere API using the OpenAI-compatible interface.
    This allows us to use Cohere's models with the same interface as OpenAI.
    """
    
    def __init__(self, api_key: str = None):
        # Use Cohere API key from environment or parameter
        super().__init__(api_key)
        
        # Override the client to specifically use Cohere
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.cohere.ai/v1"  # Cohere's OpenAI-compatible endpoint
        )
        
        # Use Cohere's command-r-plus model which supports tool calling
        self.model = "command-r-plus"
        
    def format_tools_for_llm(self, tools: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Format tools in the way Cohere expects them.
        Cohere uses a slightly different format than OpenAI.
        """
        formatted_tools = []
        for tool in tools:
            # Convert OpenAI-style function definitions to Cohere format
            formatted_tool = {
                "name": tool["function"]["name"],
                "description": tool["function"]["description"],
                "parameter_definitions": {}
            }
            
            # Convert parameters
            for param_name, param_details in tool["function"]["parameters"]["properties"].items():
                param_type = param_details["type"]
                
                # Map OpenAI types to Cohere types
                if param_type == "string":
                    cohere_type = "str"
                elif param_type == "integer" or param_type == "number":
                    cohere_type = "int"
                elif param_type == "boolean":
                    cohere_type = "bool"
                else:
                    cohere_type = "str"  # default fallback
                
                formatted_tool["parameter_definitions"][param_name] = {
                    "type": cohere_type,
                    "required": param_name in tool["function"]["parameters"].get("required", []),
                    "description": param_details.get("description", "")
                }
            
            formatted_tools.append(formatted_tool)
        
        return formatted_tools
    
    def call_llm(self, messages: List[Dict[str, str]], tools: List[Dict[str, Any]] = None, 
                 tool_choice: str = None) -> Any:
        """
        Call the Cohere LLM with messages and optional tools.
        """
        # Prepare the parameters for Cohere API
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