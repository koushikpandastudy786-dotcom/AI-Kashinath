from flask import Flask, render_template, request, jsonify
import os
import sqlite3
from datetime import datetime
import pyttsx3
import speech_recognition as sr
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'kashinath_secret_key'


engine = pyttsx3.init()
engine.setProperty('rate', 150)


recognizer = sr.Recognizer()


DB_PATH = 'kashinath_knowledge.db'

def init_database():
    """Initialize the knowledge database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS institute_data (
            id INTEGER PRIMARY KEY,
            category TEXT,
            question TEXT UNIQUE,
            answer TEXT,
            created_at TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS learned_responses (
            id INTEGER PRIMARY KEY,
            user_question TEXT,
            bot_response TEXT,
            confidence REAL,
            learned_at TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY,
            user_message TEXT,
            bot_response TEXT,
            timestamp TIMESTAMP
        )
    ''')
    

    initial_data = [
        ('About', 'What is Kashinath Institute?', 
         'Kashinath Institute of Technology and Research is a premier DMLT college in Baripada, Odisha. We offer quality education in Diploma in Medical Laboratory Technology.'),
        ('Courses', 'What courses do you offer?', 
         'We offer Diploma in Medical Laboratory Technology (DMLT) - a 2-year program recognized by the government.'),
        ('Admission', 'How do I apply for admission?', 
         'You can apply through our online portal or visit our campus directly. We accept students with 12th pass (PCB) qualification.'),
        ('Contact', 'What is your contact number?', 
         'For more information, contact us at: +91-XXXX-XXXX-XX or visit our campus in Baripada.'),
        ('Location', 'Where is the institute located?', 
         'Kashinath Institute is located in Baripada, Odisha, a town known for its educational institutions.'),
        ('Facilities', 'What facilities are available?', 
         'We provide modern laboratory equipment, experienced faculty, library, computer lab, and hostel facilities.'),
        ('Fee', 'What is the course fee?', 
         'The course fee is competitive and varies based on category. Please contact our admission office for exact details.'),
        ('Duration', 'How long is the DMLT course?', 
         'The DMLT course is a 2-year program divided into 4 semesters.'),
    ]
    
    for category, question, answer in initial_data:
        try:
            cursor.execute('''
                INSERT INTO institute_data (category, question, answer, created_at)
                VALUES (?, ?, ?, ?)
            ''', (category, question, answer, datetime.now()))
        except sqlite3.IntegrityError:
            pass  
    
    conn.commit()
    conn.close()

def get_all_questions():
    """Retrieve all Q&A pairs from database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT question, answer FROM institute_data')
    data = cursor.fetchall()
    conn.close()
    return data

def find_best_match(user_query):
    """Find the best matching answer using TF-IDF and cosine similarity"""
    qa_pairs = get_all_questions()
    
    if not qa_pairs:
        return None, 0
    
    questions = [pair[0] for pair in qa_pairs]
    
    
    vectorizer = TfidfVectorizer(analyzer='char', ngram_range=(2, 2))
    tfidf_matrix = vectorizer.fit_transform(questions + [user_query])
    
    
    similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    best_idx = np.argmax(similarities[0])
    best_score = similarities[0][best_idx]
    
    if best_score > 0.3:  
        return qa_pairs[best_idx][1], float(best_score)
    
    return None, best_score

def add_learned_response(user_question, bot_response, confidence):
    """Store learned responses for future improvement"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO learned_responses (user_question, bot_response, confidence, learned_at)
        VALUES (?, ?, ?, ?)
    ''', (user_question, bot_response, confidence, datetime.now()))
    conn.commit()
    conn.close()

def save_chat_history(user_msg, bot_msg):
    """Save conversation history"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO chat_history (user_message, bot_response, timestamp)
        VALUES (?, ?, ?)
    ''', (user_msg, bot_msg, datetime.now()))
    conn.commit()
    conn.close()

def speak(text):
    """Convert text to speech"""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Text-to-speech error: {e}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    data = request.json
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    

    answer, confidence = find_best_match(user_message)
    
    if answer is None:
        bot_response = "I'm not sure about that. Could you rephrase your question or provide more details?"
        confidence = 0
    else:
        bot_response = answer
    
    
    if 0.3 <= confidence < 0.9:
        add_learned_response(user_message, bot_response, confidence)
    
    
    save_chat_history(user_message, bot_response)
    
    return jsonify({
        'response': bot_response,
        'confidence': confidence,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/speak', methods=['POST'])
def speak_response():
    """Convert bot response to speech"""
    data = request.json
    text = data.get('text', '')
    
    if text:
        speak(text)
    
    return jsonify({'status': 'success'})

@app.route('/api/recognize', methods=['POST'])
def recognize_speech():
    """Recognize speech from microphone"""
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            return jsonify({'text': text, 'status': 'success'})
    except sr.UnknownValueError:
        return jsonify({'error': 'Could not understand audio', 'status': 'error'}), 400
    except sr.RequestError as e:
        return jsonify({'error': str(e), 'status': 'error'}), 400
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500

@app.route('/api/add-knowledge', methods=['POST'])
def add_knowledge():
    """Add new Q&A pair to knowledge base (Learning)"""
    data = request.json
    question = data.get('question', '').strip()
    answer = data.get('answer', '').strip()
    category = data.get('category', 'General')
    
    if not question or not answer:
        return jsonify({'error': 'Question and answer required'}), 400
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO institute_data (category, question, answer, created_at)
            VALUES (?, ?, ?, ?)
        ''', (category, question, answer, datetime.now()))
        conn.commit()
        return jsonify({'status': 'success', 'message': 'New knowledge added!'})
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Question already exists'}), 400
    finally:
        conn.close()

@app.route('/api/chat-history', methods=['GET'])
def get_chat_history():
    """Retrieve chat history"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT user_message, bot_response, timestamp FROM chat_history ORDER BY timestamp DESC LIMIT 50')
    history = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'history': [
            {'user': h[0], 'bot': h[1], 'time': h[2]} 
            for h in history
        ]
    })

if __name__ == '__main__':
    init_database()
    app.run(debug=True, host='0.0.0.0', port=5000)
