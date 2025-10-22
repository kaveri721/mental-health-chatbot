
# Create app.py - Main Streamlit Application
app_py_content = '''import streamlit as st
from datetime import datetime
import json
from utils.sentiment_analyzer import analyze_sentiment
from utils.response_generator import generate_response
import config

# Page configuration
st.set_page_config(
    page_title="Mental Health Companion",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #4CAF50;
        text-align: center;
        padding: 20px;
    }
    .chat-message {
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #e3f2fd;
        margin-left: 20%;
    }
    .bot-message {
        background-color: #f1f8e9;
        margin-right: 20%;
    }
    .sidebar-info {
        background-color: #fff3e0;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []

# Main header
st.markdown('<div class="main-header">🧠 Mental Health Companion Chatbot</div>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("💡 About")
    st.markdown("""
    This AI-powered chatbot provides:
    - 🎯 Emotional support and guidance
    - 🧘 Stress management techniques
    - 💭 Active listening
    - 📊 Mood tracking
    - 🌟 Positive affirmations
    """)
    
    st.markdown("---")
    st.header("🎨 Features")
    st.markdown("""
    - **Sentiment Analysis**: Detects your emotional state
    - **Empathetic Responses**: Provides caring, supportive messages
    - **24/7 Availability**: Always here when you need support
    - **Privacy First**: Your conversations are confidential
    """)
    
    st.markdown("---")
    st.header("📊 Session Info")
    st.info(f"Messages: {len(st.session_state.messages)}")
    
    if st.button("🔄 Clear Conversation"):
        st.session_state.messages = []
        st.session_state.conversation_history = []
        st.rerun()
    
    st.markdown("---")
    st.warning("⚠️ **Disclaimer**: This chatbot is not a substitute for professional mental health care. If you're experiencing a crisis, please contact a mental health professional or emergency services.")

# Main chat interface
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("💬 Chat Interface")
    
    # Display chat messages
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f'<div class="chat-message user-message"><b>You:</b><br>{message["content"]}</div>', 
                           unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-message bot-message"><b>Companion:</b><br>{message["content"]}</div>', 
                           unsafe_allow_html=True)

with col2:
    st.subheader("😊 Mood Tracker")
    if st.session_state.messages:
        # Get sentiment of last user message
        user_messages = [m for m in st.session_state.messages if m["role"] == "user"]
        if user_messages:
            last_sentiment = user_messages[-1].get("sentiment", "neutral")
            
            mood_emoji = {
                "positive": "😊",
                "negative": "😔",
                "neutral": "😐"
            }
            
            mood_color = {
                "positive": "#4CAF50",
                "negative": "#f44336",
                "neutral": "#FFC107"
            }
            
            st.markdown(f"""
            <div style="text-align: center; padding: 20px; background-color: {mood_color.get(last_sentiment, '#FFC107')}; 
                        border-radius: 10px; color: white;">
                <h1>{mood_emoji.get(last_sentiment, '😐')}</h1>
                <h3>{last_sentiment.upper()}</h3>
            </div>
            """, unsafe_allow_html=True)

# User input
st.markdown("---")
user_input = st.text_area("💭 Share your thoughts...", height=100, placeholder="Type your message here...")

col_send, col_space = st.columns([1, 3])
with col_send:
    send_button = st.button("📤 Send", use_container_width=True)

if send_button and user_input:
    # Analyze sentiment
    sentiment_result = analyze_sentiment(user_input)
    
    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "sentiment": sentiment_result["label"],
        "timestamp": datetime.now().isoformat()
    })
    
    # Generate response
    response = generate_response(user_input, sentiment_result)
    
    # Store bot message
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "timestamp": datetime.now().isoformat()
    })
    
    st.rerun()

# Welcome message
if len(st.session_state.messages) == 0:
    st.info("""
    👋 **Welcome to your Mental Health Companion!**
    
    I'm here to listen, support, and help you navigate your emotions. Feel free to share what's on your mind.
    You can talk about:
    - How you're feeling today
    - Stress or anxiety you're experiencing
    - Things that are bothering you
    - Or just chat about anything!
    
    Remember: I'm here to support you, but I'm not a replacement for professional mental health care.
    """)
'''

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(app_py_content)

print("✅ Created app.py")
