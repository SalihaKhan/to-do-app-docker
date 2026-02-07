# Converting OpenAI Agents SDK to Cohere API

## Explanation of Changes

### 1. Client Initialization
- Replace `openai.OpenAI()` with `cohere.Client()`
- Update authentication from `OPENAI_API_KEY` to `COHERE_API_KEY`
- Import cohere library instead of openai

### 2. Model References
- Replace OpenAI model names (e.g., "gpt-4", "gpt-3.5-turbo") with Cohere models (e.g., "command-r-plus", "command-r", "command")
- Update model selection logic to use Cohere-specific models

### 3. Message Format Conversion
- OpenAI uses a messages array with role/content pairs
- Cohere uses a different structure with separate preamble, chat_history, and message fields
- Need to transform conversation history to fit Cohere's format

### 4. Function Calling → Tool Use
- OpenAI's function calling becomes Cohere's tool use capability
- Transform function definitions to Cohere's tool format
- Handle tool results differently in Cohere's response structure

### 5. Response Processing
- Adapt to Cohere's response format which differs from OpenAI's
- Extract text and tool calls from Cohere's response structure
- Handle streaming responses if needed (Cohere supports streaming too)

## Cohere-Compatible Agent Architecture

### Agent Class
```python
import cohere
from typing import List, Dict, Any, Callable
import os

class CohereAgent:
    def __init__(self, model: str = "command-r-plus", temperature: float = 0.3, max_tokens: int = 1000):
        self.client = cohere.Client(api_key=os.getenv("COHERE_API_KEY"))
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.tools = []
    
    def add_tool(self, tool_def: Dict[str, Any]):
        """Add a tool definition to the agent"""
        self.tools.append(tool_def)
    
    def run(self, user_input: str, chat_history: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """Execute the agent with user input"""
        if chat_history is None:
            chat_history = []
        
        response = self.client.chat(
            model=self.model,
            message=user_input,
            chat_history=chat_history,
            tools=self.tools,
            force_single_step=False,  # Allow multiple tool calls if needed
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        
        return {
            "text": response.text,
            "tool_calls": response.tool_calls if hasattr(response, 'tool_calls') else [],
            "chat_history": response.chat_history
        }
```

### Tool Definition Format
```python
# OpenAI function format:
openai_tool = {
    "type": "function",
    "function": {
        "name": "get_current_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city and state, e.g. San Francisco, CA"
                },
                "unit": {
                    "type": "string",
                    "enum": ["celsius", "fahrenheit"]
                }
            },
            "required": ["location"]
        }
    }
}

# Cohere tool format:
cohere_tool = {
    "name": "get_current_weather",
    "description": "Get the current weather in a given location",
    "parameter_definitions": {
        "location": {
            "description": "The city and state, e.g. San Francisco, CA",
            "type": "str",
            "required": True
        },
        "unit": {
            "description": "Temperature unit",
            "type": "str",
            "required": False,
            "enum": ["celsius", "fahrenheit"]
        }
    }
}
```

### Runner Class
```python
class CohereRunner:
    def __init__(self, agent: CohereAgent):
        self.agent = agent
    
    def submit_message(self, user_input: str, thread_id: str = None) -> Dict[str, Any]:
        """Submit a message to the agent"""
        # In a real implementation, you'd manage conversation state by thread_id
        # For simplicity, we'll just run the agent directly
        return self.agent.run(user_input)
    
    def get_response(self, run_result: Dict[str, Any]) -> str:
        """Extract the response from the agent's result"""
        return run_result.get("text", "")
    
    def execute_tools(self, tool_calls: List[Dict[str, Any]], available_tools: Dict[str, Callable]) -> List[Dict[str, Any]]:
        """Execute the tools called by the agent"""
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.get("name")
            parameters = tool_call.get("parameters", {})
            
            if tool_name in available_tools:
                try:
                    result = available_tools[tool_name](**parameters)
                    results.append({
                        "call_id": tool_call.get("id"),
                        "output": result
                    })
                except Exception as e:
                    results.append({
                        "call_id": tool_call.get("id"),
                        "error": str(e)
                    })
            else:
                results.append({
                    "call_id": tool_call.get("id"),
                    "error": f"Tool {tool_name} not found"
                })
        return results
```

### Complete Example Implementation
```python
import cohere
from typing import List, Dict, Any, Callable
import os

class CohereTodoAgent:
    def __init__(self, model: str = "command-r-plus", temperature: float = 0.3, max_tokens: int = 1000):
        self.client = cohere.Client(api_key=os.getenv("COHERE_API_KEY"))
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.tools = [
            {
                "name": "add_task",
                "description": "Add a new task to the user's todo list",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "title": {
                        "description": "The title of the task",
                        "type": "str",
                        "required": True
                    },
                    "description": {
                        "description": "The description of the task",
                        "type": "str",
                        "required": False
                    }
                }
            },
            {
                "name": "list_tasks",
                "description": "List the user's tasks",
                "parameter_definitions": {
                    "user_id": {
                        "description": "The ID of the user",
                        "type": "str",
                        "required": True
                    },
                    "status": {
                        "description": "Filter tasks by status",
                        "type": "str",
                        "required": False,
                        "enum": ["all", "pending", "completed"]
                    }
                }
            }
        ]
    
    def run(self, user_input: str, chat_history: List[Dict[str, str]] = None) -> Dict[str, Any]:
        if chat_history is None:
            chat_history = []
        
        response = self.client.chat(
            model=self.model,
            message=user_input,
            chat_history=chat_history,
            tools=self.tools,
            force_single_step=False,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        
        return {
            "text": response.text,
            "tool_calls": response.tool_calls if hasattr(response, 'tool_calls') else [],
            "finish_reason": response.finish_reason
        }

# Usage example:
def main():
    agent = CohereTodoAgent()
    
    # Simulate a conversation
    chat_history = []
    
    user_input = "Add a task to buy groceries"
    result = agent.run(user_input, chat_history)
    
    print(f"Response: {result['text']}")
    print(f"Tool calls: {result['tool_calls']}")
    
    # In a real implementation, you would execute the tools here
    # and then continue the conversation
```

## Safe Defaults for Temperature and Max Tokens

### Temperature Settings
- **Creative tasks**: 0.7-0.9 (more exploration)
- **Balanced tasks**: 0.5-0.7 (good for most applications)
- **Deterministic tasks**: 0.1-0.3 (for consistent, predictable outputs)
- **Recommended for Todo Chatbot**: 0.3 (to maintain consistency while allowing some creativity)

### Max Tokens Settings
- **Short responses**: 100-200 tokens
- **Medium responses**: 300-500 tokens
- **Long responses**: 500-1000 tokens
- **Recommended for Todo Chatbot**: 500 tokens (allows for detailed responses without being too verbose)

### Recommended Configuration for Todo Chatbot
```python
DEFAULT_MODEL = "command-r-plus"  # Best balance of intelligence and speed
DEFAULT_TEMPERATURE = 0.3         # Deterministic but not robotic
DEFAULT_MAX_TOKENS = 500          # Good length for task management responses
```

## Key Differences to Remember

1. **Tool Format**: Cohere uses a different JSON schema for tool definitions
2. **Response Structure**: Cohere's response object has different field names
3. **Chat History**: Cohere expects a different format for conversation history
4. **Streaming**: If using streaming, Cohere's event structure differs from OpenAI's
5. **Error Handling**: Cohere may raise different exceptions than OpenAI

By following these patterns, you can successfully migrate from OpenAI's Agents SDK to Cohere while preserving the same abstractions and business logic.