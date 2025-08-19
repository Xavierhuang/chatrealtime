import asyncio
import json
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any, AsyncGenerator, Optional
from openai import AsyncOpenAI
from config import Config

class ProactiveAgent:
    def __init__(self):
        try:
            self.client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)
        except TypeError:
            import httpx
            self.client = AsyncOpenAI(
                api_key=Config.OPENAI_API_KEY,
                http_client=httpx.AsyncClient()
            )
        
        self.conversation_history: List[Dict[str, str]] = []
        self.model = Config.OPENAI_MODEL
        self.user_profile = {}
        self.conversation_context = {
            "last_interaction": None,
            "interaction_count": 0,
            "topics_discussed": [],
            "user_preferences": {},
            "suggested_actions": [],
            "last_idle_message": None
        }
        self.proactive_triggers = {
            "idle_timeout": 30,  # 30 seconds (more reasonable for real use)
            "daily_checkin": True,
            "context_awareness": True,
            "suggestion_frequency": 3  # Suggest every 3 interactions
        }
    
    def add_message(self, role: str, content: str):
        """Add a message to the conversation history."""
        self.conversation_history.append({
            "role": role, 
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        self.conversation_context["last_interaction"] = datetime.now()
        self.conversation_context["interaction_count"] += 1
    
    def update_user_profile(self, key: str, value: Any):
        """Update user profile information."""
        self.user_profile[key] = value
    
    def analyze_conversation_context(self) -> Dict[str, Any]:
        """Analyze conversation context for proactive opportunities."""
        analysis = {
            "topics": [],
            "sentiment": "neutral",
            "user_engagement": "medium",
            "suggested_actions": [],
            "follow_up_questions": []
        }
        
        # Extract topics from recent messages
        recent_messages = self.conversation_history[-10:] if len(self.conversation_history) > 10 else self.conversation_history
        for msg in recent_messages:
            if msg["role"] == "user":
                # Simple topic extraction (can be enhanced with NLP)
                content = msg["content"].lower()
                if any(word in content for word in ["help", "assist", "support"]):
                    analysis["topics"].append("help_request")
                if any(word in content for word in ["weather", "temperature", "forecast"]):
                    analysis["topics"].append("weather")
                if any(word in content for word in ["schedule", "calendar", "appointment"]):
                    analysis["topics"].append("scheduling")
                if any(word in content for word in ["news", "update", "latest"]):
                    analysis["topics"].append("news")
        
        # Determine if proactive action is needed
        if self.conversation_context["interaction_count"] % self.proactive_triggers["suggestion_frequency"] == 0:
            analysis["suggested_actions"].append("offer_suggestions")
        
        if self.should_check_in():
            analysis["suggested_actions"].append("daily_checkin")
        
        return analysis
    
    def should_check_in(self) -> bool:
        """Determine if a daily check-in is needed."""
        if not self.proactive_triggers["daily_checkin"]:
            return False
        
        last_checkin = self.user_profile.get("last_daily_checkin")
        if not last_checkin:
            return True
        
        try:
            last_checkin_date = datetime.fromisoformat(last_checkin).date()
            return last_checkin_date < datetime.now().date()
        except:
            return True
    
    def is_idle(self) -> bool:
        """Check if the user has been idle for too long."""
        if not self.conversation_context["last_interaction"]:
            return False
        
        time_diff = datetime.now() - self.conversation_context["last_interaction"]
        return time_diff.total_seconds() > self.proactive_triggers["idle_timeout"]
    
    async def check_idle_and_respond(self) -> Optional[str]:
        """Check if user is idle and return a proactive message if needed."""
        if self.is_idle():
            # Check if we've already sent an idle message recently (within 2 minutes)
            last_idle = self.conversation_context.get("last_idle_message")
            if last_idle:
                try:
                    last_idle_time = datetime.fromisoformat(last_idle)
                    time_since_last_idle = (datetime.now() - last_idle_time).total_seconds()
                    if time_since_last_idle < 120:  # 2 minutes cooldown
                        return None
                except:
                    pass
            
            # Send idle message and record the time
            idle_message = await self.generate_idle_message()
            self.conversation_context["last_idle_message"] = datetime.now().isoformat()
            return idle_message
        return None
    
    async def generate_idle_message(self) -> str:
        """Generate a message for when the user has been idle."""
        current_time = datetime.now()
        time_greeting = "Good morning" if current_time.hour < 12 else "Good afternoon" if current_time.hour < 17 else "Good evening"
        
        # Get context for more personalized idle message
        context = self.analyze_conversation_context()
        
        if context["topics"]:
            topics_str = ", ".join(context["topics"])
            return f"💭 Just checking in - we were discussing {topics_str}. Need any help with that, or is there something else I can assist you with?"
        else:
            return f"💭 Just checking in - is there anything I can help you with? I'm here if you need assistance with questions, tasks, or creative projects."
    
    async def generate_proactive_message(self, context: Dict[str, Any]) -> Optional[str]:
        """Generate a proactive message based on context."""
        if not context["suggested_actions"]:
            return None
        
        system_prompt = f"""You are a proactive AI assistant. Based on the conversation context, generate a helpful, proactive message.

Context:
- Topics discussed: {context['topics']}
- User engagement: {context['user_engagement']}
- Suggested actions: {context['suggested_actions']}
- Conversation count: {self.conversation_context['interaction_count']}

Generate a brief, helpful proactive message that:
1. Shows you're paying attention to the conversation
2. Offers relevant suggestions or assistance
3. Is conversational and not pushy
4. Relates to the topics being discussed

Keep it under 2 sentences and make it feel natural."""

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": "Generate a proactive message based on the context."}
                ],
                max_tokens=100,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating proactive message: {e}")
            return None
    
    async def get_suggestions(self, context: Dict[str, Any]) -> List[str]:
        """Generate contextual suggestions for the user."""
        suggestions = []
        
        if "weather" in context["topics"]:
            suggestions.append("Would you like me to check the weather forecast for your location?")
        
        if "scheduling" in context["topics"]:
            suggestions.append("I can help you manage your schedule or set reminders.")
        
        if "news" in context["topics"]:
            suggestions.append("Would you like me to find the latest news on topics you're interested in?")
        
        if "help_request" in context["topics"]:
            suggestions.append("I'm here to help! What specific assistance do you need?")
        
        # Add general suggestions if no specific topics
        if not context["topics"]:
            suggestions.extend([
                "I can help you with research, writing, or problem-solving.",
                "Would you like me to summarize any information or explain a concept?",
                "I can assist with planning, brainstorming, or creative tasks."
            ])
        
        return suggestions[:3]  # Limit to 3 suggestions
    
    async def get_response(self, user_message: str) -> str:
        """Get a response from the AI with proactive elements."""
        try:
            # Add user message to history
            self.add_message("user", user_message)
            
            # Analyze context for proactive opportunities
            context = self.analyze_conversation_context()
            
            # Get base response
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=self.get_conversation_context(),
                max_tokens=1000,
                temperature=0.7
            )
            
            assistant_message = response.choices[0].message.content
            self.add_message("assistant", assistant_message)
            
            # Add proactive elements if appropriate
            if context["suggested_actions"]:
                suggestions = await self.get_suggestions(context)
                if suggestions:
                    assistant_message += "\n\n💡 **Suggestions:**\n" + "\n".join(f"• {s}" for s in suggestions)
            
            return assistant_message
            
        except Exception as e:
            error_message = f"Error getting response: {str(e)}"
            print(error_message)
            return error_message
    
    async def stream_response(self, user_message: str) -> AsyncGenerator[str, None]:
        """Stream response with proactive elements."""
        try:
            # Add user message to history
            self.add_message("user", user_message)
            
            # Analyze context
            context = self.analyze_conversation_context()
            
            # Stream base response
            stream = await self.client.chat.completions.create(
                model=self.model,
                messages=self.get_conversation_context(),
                max_tokens=1000,
                temperature=0.7,
                stream=True
            )
            
            full_response = ""
            async for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    yield content
            
            # Add complete response to history
            self.add_message("assistant", full_response)
            
            # Add proactive suggestions after streaming
            if context["suggested_actions"]:
                suggestions = await self.get_suggestions(context)
                if suggestions:
                    yield "\n\n💡 **Suggestions:**\n"
                    for suggestion in suggestions:
                        yield f"• {suggestion}\n"
            
        except Exception as e:
            error_message = f"Error streaming response: {str(e)}"
            print(error_message)
            yield error_message
    
    async def initiate_conversation(self) -> str:
        """Initiate a proactive conversation."""
        current_time = datetime.now()
        time_greeting = "Good morning" if current_time.hour < 12 else "Good afternoon" if current_time.hour < 17 else "Good evening"
        
        # Check if it's been a while since last interaction
        if self.conversation_context["last_interaction"]:
            time_diff = current_time - self.conversation_context["last_interaction"]
            if time_diff.total_seconds() > self.proactive_triggers["idle_timeout"]:
                return f"{time_greeting}! I noticed you've been away for a while. Is there anything I can help you with today?"
        
        # Daily check-in
        if self.should_check_in():
            self.update_user_profile("last_daily_checkin", current_time.isoformat())
            return f"{time_greeting}! How can I assist you today? I'm here to help with any tasks, questions, or creative projects you might have."
        
        # Context-aware initiation
        if self.conversation_context["interaction_count"] > 0:
            recent_topics = self.analyze_conversation_context()["topics"]
            if recent_topics:
                return f"I see we've been discussing {', '.join(recent_topics)}. Would you like to continue with that or explore something new?"
        
        return f"{time_greeting}! I'm here and ready to help. What would you like to work on today?"
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get a summary of the conversation with proactive insights."""
        summary = {
            "message_count": len(self.conversation_history),
            "user_messages": len([msg for msg in self.conversation_history if msg["role"] == "user"]),
            "assistant_messages": len([msg for msg in self.conversation_history if msg["role"] == "assistant"]),
            "history": self.conversation_history,
            "user_profile": self.user_profile,
            "conversation_context": self.conversation_context,
            "proactive_insights": self.analyze_conversation_context()
        }
        return summary
    
    def get_conversation_context(self) -> List[Dict[str, str]]:
        """Get the current conversation context for the API call."""
        return self.conversation_history.copy()
    
    def clear_conversation(self):
        """Clear the conversation history."""
        self.conversation_history = []
        self.conversation_context["interaction_count"] = 0
        self.conversation_context["topics_discussed"] = []
