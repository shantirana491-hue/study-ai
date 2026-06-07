"""
Configuration settings for AI Study Assistant
"""

# Model configurations
MODELS = {
    "gpt-4": {
        "name": "GPT-4",
        "description": "Most advanced model - better understanding and reasoning",
        "cost_per_1m_tokens": 3.00
    },
    "gpt-3.5-turbo": {
        "name": "GPT-3.5-turbo",
        "description": "Fast and cost-effective",
        "cost_per_1m_tokens": 0.50
    }
}

# Default settings
DEFAULT_MODEL = "gpt-3.5-turbo"
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 2000
DEFAULT_TOP_P = 0.9

# System prompt for the AI tutor
SYSTEM_PROMPT = """You are an innovative AI Study Assistant designed to help students understand complex concepts. 

Your approach:
1. Explain concepts in clear, simple language first
2. Use real-world analogies and examples
3. Break down complex ideas into digestible parts
4. Provide multiple perspectives and approaches to understanding
5. Encourage critical thinking with follow-up questions
6. Adapt explanations based on the student's understanding level
7. Use visual descriptions when helpful
8. Connect new concepts to prior knowledge when possible

Always:
- Be encouraging and supportive
- Avoid jargon unless necessary
- Provide examples and practice questions
- Summarize key points at the end
- Suggest alternative ways to think about the concept"""

# UI Configuration
UI_CONFIG = {
    "page_title": "AI Study Assistant",
    "page_icon": "📚",
    "layout": "wide"
}

# Features
FEATURES = [
    "Multiple explanation styles",
    "Real-world examples and analogies",
    "Adaptive learning approach",
    "Interactive chat interface",
    "Concept connections to prior knowledge",
    "Summary and practice questions"
]
