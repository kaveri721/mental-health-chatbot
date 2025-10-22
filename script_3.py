
# Create utils/response_generator.py
response_generator_content = '''"""
Response Generation Module
Generates empathetic responses based on sentiment and context
"""

import random
from utils.sentiment_analyzer import get_emotion_keywords

class ResponseGenerator:
    def __init__(self):
        self.positive_responses = [
            "That's wonderful to hear! 😊 It's great that you're feeling positive. What's contributing to your good mood?",
            "I'm so glad you're feeling well! 🌟 Positive emotions are so important. Keep nurturing that feeling!",
            "That sounds really positive! It's beautiful to see you in such good spirits. Tell me more about what's making you happy!",
            "I'm happy for you! 😄 Celebrating the good moments is essential for our mental well-being.",
            "That's fantastic! Your positive energy is contagious. What are you most grateful for today?"
        ]
        
        self.negative_responses = [
            "I hear you, and I'm sorry you're going through this. 💙 Your feelings are valid. Would you like to talk more about what's bothering you?",
            "That sounds really difficult. I want you to know that it's okay to feel this way. Can you tell me more about what's happening?",
            "I'm here for you. 🤗 What you're feeling is important, and I'm listening. Take your time to share what's on your mind.",
            "I understand this is tough for you. Remember, difficult emotions are temporary. I'm here to support you through this.",
            "Thank you for sharing that with me. It takes courage to express difficult feelings. How can I best support you right now?"
        ]
        
        self.neutral_responses = [
            "I'm listening. Tell me more about what's on your mind. 👂",
            "I see. Can you elaborate on that? I'd like to understand better.",
            "Thank you for sharing. What else would you like to talk about?",
            "I'm here to listen. Feel free to share whatever is on your mind.",
            "I appreciate you opening up. What aspects of this would you like to explore?"
        ]
        
        self.coping_strategies = {
            'anxiety': [
                "\\n\\n🌬️ Try deep breathing: Inhale for 4 counts, hold for 4, exhale for 4.",
                "\\n\\n🧘 Grounding exercise: Name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell, and 1 you can taste.",
                "\\n\\n📝 Writing down your worries can help externalize them and make them feel more manageable."
            ],
            'depression': [
                "\\n\\n☀️ Small steps matter. Even getting out of bed or taking a shower is an achievement.",
                "\\n\\n🚶 A short walk, even just 5 minutes, can help shift your mood.",
                "\\n\\n🤝 Reaching out to someone you trust, even just for a brief chat, can make a difference."
            ],
            'anger': [
                "\\n\\n⏸️ Take a pause. Count to 10 before responding to what's frustrating you.",
                "\\n\\n💪 Physical activity can help release tension. Try some stretching or a quick workout.",
                "\\n\\n✍️ Journaling your feelings can help you process anger constructively."
            ],
            'loneliness': [
                "\\n\\n📞 Consider reaching out to a friend or family member, even if it's just a quick message.",
                "\\n\\n🌐 Online communities can provide connection when physical interaction isn't possible.",
                "\\n\\n🐾 If possible, spending time with pets can provide comfort and companionship."
            ]
        }
        
        self.affirmations = [
            "\\n\\n💫 Remember: You are stronger than you think.",
            "\\n\\n🌱 Growth happens in uncomfortable spaces. You're doing great.",
            "\\n\\n⭐ Your feelings are valid, and so are you.",
            "\\n\\n🌈 This too shall pass. Better days are ahead.",
            "\\n\\n💪 You've overcome challenges before, and you can do it again."
        ]
    
    def generate_response(self, user_input, sentiment_result):
        """
        Generate an empathetic response based on sentiment analysis
        
        Args:
            user_input (str): User's message
            sentiment_result (dict): Sentiment analysis results
            
        Returns:
            str: Generated response
        """
        sentiment_label = sentiment_result['label']
        emotions = get_emotion_keywords(user_input)
        
        # Select base response based on sentiment
        if sentiment_label == 'positive':
            base_response = random.choice(self.positive_responses)
        elif sentiment_label == 'negative':
            base_response = random.choice(self.negative_responses)
        else:
            base_response = random.choice(self.neutral_responses)
        
        # Add coping strategies if specific emotions are detected
        additional_support = ""
        if emotions:
            for emotion in emotions:
                if emotion in self.coping_strategies:
                    strategy = random.choice(self.coping_strategies[emotion])
                    additional_support += strategy
                    break
        
        # Add affirmation for negative sentiments
        affirmation = ""
        if sentiment_label == 'negative':
            affirmation = random.choice(self.affirmations)
        
        # Combine all parts
        full_response = base_response + additional_support + affirmation
        
        return full_response

# Create singleton instance
_generator = ResponseGenerator()

def generate_response(user_input, sentiment_result):
    """
    Wrapper function for response generation
    """
    return _generator.generate_response(user_input, sentiment_result)
'''

with open('utils/response_generator.py', 'w', encoding='utf-8') as f:
    f.write(response_generator_content)

print("✅ Created utils/response_generator.py")
