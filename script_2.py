
# Create utils/sentiment_analyzer.py
import os
os.makedirs('utils', exist_ok=True)

sentiment_analyzer_content = '''"""
Sentiment Analysis Module
Uses NLTK VADER for sentiment analysis
"""

import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import ssl

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Download required NLTK data
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon', quiet=True)

def analyze_sentiment(text):
    """
    Analyze sentiment of given text using VADER
    
    Args:
        text (str): Input text to analyze
        
    Returns:
        dict: Sentiment scores and label
    """
    sia = SentimentIntensityAnalyzer()
    scores = sia.polarity_scores(text)
    
    # Determine sentiment label
    compound = scores['compound']
    if compound >= 0.05:
        label = 'positive'
    elif compound <= -0.05:
        label = 'negative'
    else:
        label = 'neutral'
    
    return {
        'scores': scores,
        'label': label,
        'compound': compound
    }

def get_emotion_keywords(text):
    """
    Extract emotion-related keywords from text
    
    Args:
        text (str): Input text
        
    Returns:
        list: List of emotion keywords found
    """
    emotion_keywords = {
        'anxiety': ['anxious', 'worried', 'nervous', 'stressed', 'tense', 'panic'],
        'depression': ['sad', 'depressed', 'hopeless', 'empty', 'numb', 'worthless'],
        'anger': ['angry', 'frustrated', 'irritated', 'mad', 'furious'],
        'fear': ['scared', 'afraid', 'terrified', 'frightened'],
        'joy': ['happy', 'joyful', 'excited', 'glad', 'cheerful'],
        'loneliness': ['lonely', 'alone', 'isolated', 'disconnected']
    }
    
    text_lower = text.lower()
    found_emotions = []
    
    for emotion, keywords in emotion_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                found_emotions.append(emotion)
                break
    
    return list(set(found_emotions))
'''

with open('utils/sentiment_analyzer.py', 'w', encoding='utf-8') as f:
    f.write(sentiment_analyzer_content)

# Create utils/__init__.py
init_content = '''"""
Utils package for Mental Health Chatbot
"""
'''

with open('utils/__init__.py', 'w', encoding='utf-8') as f:
    f.write(init_content)

print("✅ Created utils/sentiment_analyzer.py")
print("✅ Created utils/__init__.py")
