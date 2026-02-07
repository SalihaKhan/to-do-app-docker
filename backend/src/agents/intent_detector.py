from typing import Dict, Any, List, Optional
from backend.src.utils.message_formatter import extract_task_reference


class IntentDetector:
    """
    Class to detect user intent from messages, with awareness of conversation context.
    """
    
    def __init__(self):
        # Define known intents and their associated keywords
        self.intents = {
            "add_task": {
                "keywords": ["add", "create", "new", "make", "put", "schedule"],
                "patterns": [r"add\s+(?:a\s+|a\s+new\s+|an\s+)?task\s+to\s+", r"create\s+(?:a\s+)?task\s+to\s+"]
            },
            "list_tasks": {
                "keywords": ["list", "show", "see", "view", "display", "my", "tasks", "all"],
                "patterns": [r"show\s+me\s+(?:my\s+)?tasks", r"list\s+(?:my\s+)?tasks", r"what.*tasks"]
            },
            "complete_task": {
                "keywords": ["complete", "finish", "done", "mark", "as", "finished", "close"],
                "patterns": [r"mark.*as\s+complete", r"complete\s+", r"finish\s+"]
            },
            "delete_task": {
                "keywords": ["delete", "remove", "kill", "erase", "cancel", "get rid of"],
                "patterns": [r"delete\s+", r"remove\s+", r"erase\s+"]
            },
            "update_task": {
                "keywords": ["update", "change", "modify", "edit", "fix", "adjust", "set"],
                "patterns": [r"update\s+", r"change\s+", r"modify\s+"]
            }
        }
    
    def detect_intent(self, message: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Detect the intent of a user message, considering conversation context.
        
        Args:
            message: The user's message
            context: Context information from the conversation
            
        Returns:
            Dictionary with detected intent and supporting information
        """
        message_lower = message.lower().strip()
        
        # Initialize result
        result = {
            "intent": "unknown",
            "confidence": 0.0,
            "entities": {},
            "task_id": None
        }
        
        # Check for each intent
        for intent_name, intent_info in self.intents.items():
            confidence = self._calculate_intent_confidence(message_lower, intent_info)
            
            if confidence > result["confidence"]:
                result["intent"] = intent_name
                result["confidence"] = confidence
        
        # If we have context (especially task list), try to extract task references
        if context and "tasks" in context:
            task_list = context["tasks"]
            task_id = extract_task_reference(message, list(task_list.values()))
            if task_id:
                result["task_id"] = task_id
        
        # Special handling for follow-up questions that refer to previous context
        if result["intent"] == "unknown":
            result = self._handle_follow_up_intents(message_lower, context, result)
        
        return result
    
    def _calculate_intent_confidence(self, message: str, intent_info: Dict[str, Any]) -> float:
        """
        Calculate confidence score for a particular intent based on keywords and patterns.
        
        Args:
            message: The user's message (lowercase)
            intent_info: Information about the intent (keywords, patterns)
        
        Returns:
            Confidence score between 0 and 1
        """
        confidence = 0.0
        
        # Check for keywords
        for keyword in intent_info["keywords"]:
            if keyword in message:
                confidence += 0.1  # Small boost for each keyword
        
        # Check for patterns (would require regex import and compilation)
        import re
        for pattern in intent_info.get("patterns", []):
            if re.search(pattern, message, re.IGNORECASE):
                confidence += 0.3  # Larger boost for pattern matches
        
        # Cap confidence at 1.0
        return min(confidence, 1.0)
    
    def _handle_follow_up_intents(self, message: str, context: Dict[str, Any], result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle follow-up intents that rely heavily on conversation context.
        
        Args:
            message: The user's message (lowercase)
            context: Context information from the conversation
            result: Current result dictionary to update
        
        Returns:
            Updated result dictionary
        """
        # Check for common follow-up phrases
        if "previous_task" in context:
            if any(phrase in message for phrase in ["it", "that one", "the task", "mentioned"]):
                result["intent"] = "follow_up"
                result["task_id"] = context["previous_task"]
                result["confidence"] = 0.8
                return result
        
        # Check for pronoun references to tasks
        if "tasks" in context and context["tasks"]:
            task_list = list(context["tasks"].values())
            
            # Look for pronouns or indirect references
            if any(pronoun in message for pronoun in ["it", "that", "the", "above", "below", "last"]):
                # Assume user is referring to the most recently mentioned task
                most_recent_task = max(task_list, key=lambda t: t.get("created_at", 0) if isinstance(t.get("created_at"), (int, float)) else 0)
                result["task_id"] = most_recent_task.get("id")
                result["confidence"] = 0.7
                return result
        
        return result
    
    def extract_entities(self, message: str, intent: str) -> Dict[str, Any]:
        """
        Extract entities from a message based on the detected intent.
        
        Args:
            message: The user's message
            intent: The detected intent
        
        Returns:
            Dictionary of extracted entities
        """
        entities = {}
        
        if intent == "add_task":
            # Extract task title and description
            import re
            
            # Look for phrases like "add task to buy groceries" or "create a task to walk the dog"
            match = re.search(r"(?:add|create|make)\s+(?:a\s+)?(?:task|todo)\s+(?:to|for)\s+(.+?)(?:\.|$)", message, re.IGNORECASE)
            if match:
                task_detail = match.group(1).strip()
                entities["title"] = task_detail
            else:
                # If we can't parse it, use the whole message as title
                entities["title"] = message.replace("add task", "").replace("create task", "").strip()
        
        elif intent in ["complete_task", "delete_task", "update_task"]:
            # The task ID should already be in the result from context detection
            pass
        
        elif intent == "list_tasks":
            # Check for filters like "completed tasks" or "high priority"
            if "completed" in message:
                entities["filter"] = "completed"
            elif "pending" in message or "incomplete" in message:
                entities["filter"] = "pending"
            elif "high" in message and "priority" in message:
                entities["filter"] = "high_priority"
            elif "today" in message or "today's" in message:
                entities["filter"] = "today"
        
        return entities