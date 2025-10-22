
# Create setup instructions document
setup_instructions = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║                      SETUP INSTRUCTIONS FOR YOUR LAPTOP                       ║
╚═══════════════════════════════════════════════════════════════════════════════╝

STEP 1: VERIFY PYTHON INSTALLATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Open Command Prompt (Windows) or Terminal (Mac/Linux) and run:

    python --version
    
or

    python3 --version

You should see Python 3.9 or higher. If not installed, download from:
https://www.python.org/downloads/


STEP 2: CREATE PROJECT FOLDER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Create a new folder for your project:

Windows:
    mkdir C:\\Users\\YourName\\mental-health-chatbot
    cd C:\\Users\\YourName\\mental-health-chatbot

Mac/Linux:
    mkdir ~/mental-health-chatbot
    cd ~/mental-health-chatbot


STEP 3: DOWNLOAD PROJECT FILES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
I've created all the necessary files. Copy these files to your project folder:

✓ app.py
✓ config.py
✓ requirements.txt
✓ .gitignore
✓ README.md
✓ utils/__init__.py
✓ utils/sentiment_analyzer.py
✓ utils/response_generator.py


STEP 4: CREATE VIRTUAL ENVIRONMENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
In your project folder, run:

Windows:
    python -m venv venv
    venv\\Scripts\\activate

Mac/Linux:
    python3 -m venv venv
    source venv/bin/activate

You should see (venv) at the start of your command prompt.


STEP 5: INSTALL DEPENDENCIES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
With virtual environment activated, run:

    pip install -r requirements.txt

This will install:
✓ Streamlit (Web framework)
✓ NLTK (Natural Language Processing)


STEP 6: RUN THE APPLICATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Start the Streamlit app:

    streamlit run app.py

The app will automatically open in your browser at:
http://localhost:8501

If it doesn't open automatically, manually visit the URL.


STEP 7: TEST THE APPLICATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Type a message in the chat box (e.g., "I'm feeling anxious")
2. Click "Send"
3. Observe the chatbot's response
4. Check the mood tracker on the right side
5. Try different emotions and see how the bot responds


STEP 8: DEPLOY TO STREAMLIT CLOUD (FREE)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
A. SETUP GITHUB REPOSITORY

1. Create GitHub account at: https://github.com
2. Create new repository: Click "+" → "New repository"
3. Name it: "mental-health-chatbot"
4. Make it Public
5. DON'T initialize with README (we already have one)
6. Click "Create repository"

B. PUSH CODE TO GITHUB

In your project folder, run:

    git init
    git add .
    git commit -m "Initial commit: Mental Health Chatbot"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/mental-health-chatbot.git
    git push -u origin main

Replace YOUR_USERNAME with your actual GitHub username.

C. DEPLOY TO STREAMLIT CLOUD

1. Go to: https://share.streamlit.io
2. Click "Sign up" and use your GitHub account
3. Click "New app"
4. Select:
   - Repository: mental-health-chatbot
   - Branch: main
   - Main file path: app.py
5. Click "Deploy!"
6. Wait 2-3 minutes for deployment
7. Your app will be live at: https://your-app-name.streamlit.app


STEP 9: SHARE YOUR APP
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Once deployed, you'll get a public URL. Share it with:
✓ Friends and family
✓ Include in your resume/portfolio
✓ Add to LinkedIn projects
✓ Use for college assignments


TROUBLESHOOTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Problem: "python is not recognized"
Solution: Add Python to PATH or use full path to python.exe

Problem: "pip is not recognized"
Solution: Use "python -m pip" instead of "pip"

Problem: "Module not found"
Solution: Ensure virtual environment is activated

Problem: "Port already in use"
Solution: Kill the process or use: streamlit run app.py --server.port 8502

Problem: NLTK data not downloading
Solution: Run manually:
    python
    >>> import nltk
    >>> nltk.download('vader_lexicon')
    >>> exit()


NEXT STEPS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✓ Customize the responses in utils/response_generator.py
✓ Add more coping strategies
✓ Modify UI colors in app.py
✓ Add more features (voice input, mood journal, etc.)
✓ Create presentation slides for your project
✓ Document your learning journey


SUPPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
If you encounter issues:
1. Check README.md for detailed documentation
2. Read error messages carefully
3. Google the error message
4. Check Streamlit documentation: https://docs.streamlit.io
5. Visit NLTK documentation: https://www.nltk.org

╔═══════════════════════════════════════════════════════════════════════════════╗
║                          READY TO START CODING!                               ║
║                     Good luck with your project! 🚀                           ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

print(setup_instructions)

# Save to file
with open('SETUP_INSTRUCTIONS.txt', 'w', encoding='utf-8') as f:
    f.write(setup_instructions)

print("\n✅ Created SETUP_INSTRUCTIONS.txt")
