
# Create config.py
config_content = '''"""
Configuration file for Mental Health Chatbot
"""

# App Settings
APP_NAME = "Mental Health Companion Chatbot"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "AI-powered mental health support chatbot"

# Model Settings
MODEL_NAME = "NLTK VADER Sentiment Analyzer"
CONFIDENCE_THRESHOLD = 0.6

# UI Settings
PRIMARY_COLOR = "#4CAF50"
SECONDARY_COLOR = "#2196F3"
WARNING_COLOR = "#FFC107"
DANGER_COLOR = "#f44336"

# Crisis Resources
CRISIS_KEYWORDS = ['suicide', 'kill myself', 'end it all', 'harm myself', 'die']
CRISIS_MESSAGE = """
🚨 **IMPORTANT**: If you're having thoughts of self-harm or suicide, please reach out for immediate help:

**Crisis Helplines:**
- National Suicide Prevention Lifeline (US): 1-800-273-8255
- Crisis Text Line: Text HOME to 741741
- International Association for Suicide Prevention: https://www.iasp.info/resources/Crisis_Centres/

**Emergency Services:**
- Call 911 (US) or your local emergency number
- Go to your nearest emergency room

You are not alone, and there are people who care about you and want to help.
"""

# Privacy Settings
STORE_CONVERSATIONS = False
ANONYMOUS_MODE = True
'''

with open('config.py', 'w', encoding='utf-8') as f:
    f.write(config_content)

print("✅ Created config.py")
