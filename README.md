# Kashinath Institute AI Chatbot

A sophisticated AI-powered chatbot system for Kashinath Institute of Technology and Research (DMLT College, Baripada). The chatbot features voice interaction, machine learning capabilities, and can learn new information.

## Features

✨ **Core Features:**
- 🗣️ **Voice Input/Output** - Speak your questions and listen to responses
- 🤖 **AI Responses** - Intelligent matching of user questions with knowledge base
- 📚 **Machine Learning** - Learns from conversations and improves over time
- 💾 **Persistent Storage** - All conversations and learned knowledge are stored
- 📊 **Chat History** - View previous conversations
- 🧠 **Knowledge Base** - Teach the AI new Q&A pairs
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile devices

## System Requirements

- Python 3.8 or higher
- pip (Python package manager)
- Microphone (for voice input)
- Speaker (for voice output)

## Installation

### Step 1: Clone or Download the Project
```bash
cd "c:\Users\koush\OneDrive\Desktop\New folder"
```

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

If you encounter issues with pyttsx3 on Windows, you may need:
```bash
pip install pypiwin32
```

Then run:
```bash
python -m pip install --upgrade pypiwin32
```

## Running the Application

### Start the Server
```bash
python app.py
```

You should see:
```
WARNING in app.runWarnings...
 * Running on http://127.0.0.1:5000
```

### Access the Chatbot
Open your web browser and go to:
```
http://localhost:5000
```

## How to Use

### Basic Chat
1. Type your question in the input field
2. Click the send button (paper plane icon) or press Enter
3. The AI will find the best matching answer from its knowledge base

### Voice Input
1. Click the microphone button
2. Speak your question clearly
3. The app will transcribe and send it automatically

### Voice Output
1. After receiving a response, click the speaker button to hear it read aloud

### Teaching the AI (Machine Learning)
1. Click the "Teach AI" button
2. Enter a new Question-Answer pair
3. The AI will add this to its knowledge base and use it for future queries

### View Chat History
1. Click the "History" button to see all previous conversations

## Knowledge Base Structure

The chatbot starts with predefined Q&A pairs about:
- **About**: Institute information
- **Courses**: DMLT program details
- **Admission**: How to apply
- **Contact**: Contact information
- **Location**: Institute location
- **Facilities**: Available facilities
- **Fee**: Course fee information
- **Duration**: Program duration

## Technology Stack

### Backend
- **Flask** - Web framework for Python
- **SQLite** - Lightweight database for storing knowledge and chat history
- **scikit-learn** - Machine learning library for text similarity matching
- **pyttsx3** - Text-to-speech engine
- **SpeechRecognition** - Speech recognition using Google's API

### Frontend
- **HTML5** - Markup
- **CSS3** - Styling with animations
- **JavaScript** - Interactive features and API communication
- **Font Awesome** - Icons

## How the AI Works

### Text Matching Algorithm
The chatbot uses **TF-IDF (Term Frequency-Inverse Document Frequency)** and **Cosine Similarity** to:
1. Convert user questions and database questions into numerical vectors
2. Calculate similarity scores (0-1)
3. Return the answer with the highest similarity score if above threshold (0.3)
4. If no good match, suggest a refrase

### Learning Mechanism
- Stores all user interactions in the database
- Tracks conversation confidence scores
- Admin/User can manually add new Q&A pairs through the "Teach AI" feature
- New knowledge is immediately available for matching

## Database Schema

### institute_data
```
- id: Question ID
- category: Question category
- question: The question text
- answer: The answer text
- created_at: Timestamp
```

### learned_responses
```
- id: Response ID
- user_question: User's original question
- bot_response: Bot's response
- confidence: Match confidence (0-1)
- learned_at: Timestamp
```

### chat_history
```
- id: Message ID
- user_message: User's message
- bot_response: Bot's response
- timestamp: Message timestamp
```

## Configuration

### Adjusting Speech Properties
In `app.py`, modify:
```python
engine.setProperty('rate', 150)  # Speech speed (50-300)
engine.setProperty('volume', 1.0)  # Volume (0-1)
```

### Changing Similarity Threshold
In `app.py`, modify:
```python
if best_score > 0.3:  # Increase for stricter matching
```

### Database Location
The knowledge base is stored in `kashinath_knowledge.db` (SQLite file)

## Troubleshooting

### Microphone Not Working
- Check if your microphone is properly connected
- Grant browser/app microphone permissions
- Ensure Google API is accessible for speech recognition

### Speech Output Not Working
- Verify speakers are connected and enabled
- Check volume settings
- Ensure pyttsx3 is properly installed

### Poor Question Matching
- Add more Q&A pairs using the "Teach AI" feature
- Rephrase your question differently
- Check if your question is in the knowledge base

### Import Errors
```bash
pip install --upgrade -r requirements.txt
```

## Future Enhancements

- 🔍 Advanced NLP using transformer models (BERT, GPT)
- 📈 Analytics dashboard for chatbot performance
- 🌐 Multi-language support
- 🔐 User authentication and personalization
- 📲 Mobile app
- 🎯 Intent recognition for better context understanding
- 📧 Email integration for inquiry responses

## License

This project is developed for Kashinath Institute of Technology and Research.

## Support

For issues or suggestions, please contact the development team.

## Important Notes

⚠️ **For Windows Users:**
- Some antivirus software may block microphone access
- Administrator privileges might be needed for speech recognition
- Ensure pypiwin32 is installed for optimal text-to-speech

⚠️ **For MacOS/Linux Users:**
- Install required audio libraries for pyttsx3
- Microphone permissions must be granted in system settings

## Getting Started - Quick Start

```bash
# 1. Navigate to project folder
cd "c:\Users\koush\OneDrive\Desktop\New folder"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python app.py

# 4. Open browser to http://localhost:5000

# 5. Start asking questions!
```

Enjoy your AI Chatbot! 🚀
