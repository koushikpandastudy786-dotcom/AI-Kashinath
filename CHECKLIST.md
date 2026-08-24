# ✅ KASHINATH CHATBOT - INSTALLATION & LAUNCH CHECKLIST

## 🎯 Pre-Installation Checklist

### System Requirements
- [ ] Windows, Mac, or Linux operating system
- [ ] At least 500 MB free disk space
- [ ] Internet connection (for setup and voice features)
- [ ] Microphone (optional, for voice input)
- [ ] Speaker (optional, for voice output)
- [ ] Web browser (Chrome, Firefox, Safari, Edge)

### Software Requirements
- [ ] Python 3.8 or newer (download from python.org)
- [ ] pip (comes with Python)
- [ ] Text editor or IDE (optional - Notepad, VS Code, etc.)

---

## 📥 Installation Steps

### Step 1: Prepare Your System

#### Windows Users
```
✓ Install Python 3.8+
  → Go to: https://www.python.org/downloads/
  → Click "Download Python X.X.X"
  → Run installer
  → IMPORTANT: Check "Add Python to PATH"
  → Click "Install Now"

✓ Verify installation
  → Open Command Prompt
  → Type: python --version
  → Should show: Python 3.X.X
```

#### Mac Users
```
✓ Install Python (if not already installed)
  → Option 1: Homebrew
    brew install python3
  
  ✓ Verify installation
    python3 --version
```

#### Linux Users
```
✓ Install Python (if not already installed)
  sudo apt-get install python3 python3-pip
  
✓ Verify installation
  python3 --version
```

### Step 2: Navigate to Project Folder

#### Windows
```
✓ Open File Explorer
✓ Navigate to: C:\Users\[YourUsername]\OneDrive\Desktop\New folder
✓ Or: C:\Users\koush\OneDrive\Desktop\New folder
```

#### Mac/Linux
```
✓ Open Terminal
✓ Type: cd "c:\Users\koush\OneDrive\Desktop\New folder"
```

- [ ] Files visible: app.py, requirements.txt, start.bat, etc.

### Step 3: Install Dependencies

#### Windows - Easiest Way
```
✓ Double-click: start.bat
✓ Wait 2-5 minutes for installation
✓ Should see: "All checks passed! Ready to launch!"
```

#### Windows - Manual Way
```
✓ Open Command Prompt in folder
✓ Type: pip install -r requirements.txt
✓ Wait for completion
```

#### Mac/Linux
```
✓ Open Terminal in folder
✓ Type: pip3 install -r requirements.txt
✓ Wait for completion
```

- [ ] No error messages during installation
- [ ] See: "Successfully installed" message

### Step 4: Verify Installation (Optional but Recommended)

#### Windows
```
✓ Double-click: verify.bat
✓ Wait for all checks
✓ Should show: ✅ All checks passed!
```

#### All Platforms
```
✓ Run: python verify_setup.py
✓ Should show: ✅ VERIFICATION SUMMARY
✓ All checks should be green (✅)
```

- [ ] Python version: ✅ PASS
- [ ] Dependencies: ✅ PASS
- [ ] Project files: ✅ PASS
- [ ] Database: ✅ PASS
- [ ] Port availability: ✅ PASS

---

## 🚀 Launch Checklist

### Starting the Application

#### Windows - Method 1 (Easiest)
```
✓ Double-click: start.bat
✓ Black window opens
✓ Wait 10 seconds for messages
✓ Should see: "Running on http://127.0.0.1:5000"
```

#### Windows - Method 2 (Terminal)
```
✓ Open Command Prompt
✓ Navigate to project folder
✓ Type: python app.py
✓ Should see: "Running on http://127.0.0.1:5000"
```

#### Mac/Linux
```
✓ Open Terminal
✓ Navigate to project folder
✓ Type: python3 app.py
✓ Should see: "Running on http://127.0.0.1:5000"
```

- [ ] No error messages
- [ ] Server is running message appears
- [ ] Port 5000 is shown

### Accessing the Chatbot

```
✓ Open web browser (Chrome recommended)
✓ Type in address bar: http://localhost:5000
✓ Or: http://127.0.0.1:5000
✓ Press Enter
```

- [ ] Web page loads
- [ ] See: "Kashinath Institute AI Assistant" title
- [ ] Chat interface visible
- [ ] Input field and buttons visible

---

## 🧪 Functionality Testing

### Basic Chat Test
```
✓ Type: "What courses are offered?"
✓ Click send button or press Enter
✓ Bot responds with course information
✓ Response appears on left side
✓ Your question appears on right side
```

- [ ] Message sent successfully
- [ ] Bot response received
- [ ] Messages formatted correctly
- [ ] Chat scrolls properly

### Voice Input Test
```
✓ Click microphone button (🎤)
✓ Button shows "listening" state
✓ Speak your question clearly
✓ Release microphone
✓ Your speech transcribed
✓ Message auto-sent
```

- [ ] Microphone activates
- [ ] Microphone deactivates after speaking
- [ ] Text appears in input field
- [ ] Message sent automatically

**Note**: If microphone doesn't work:
- Check browser permissions
- Ensure microphone is connected
- Try a different browser

### Voice Output Test
```
✓ Click speaker button (🔊) after receiving a response
✓ Computer speakers play audio
✓ Listen to bot's response
✓ Audio plays completely
```

- [ ] Sound plays from speakers
- [ ] Voice is clear and audible
- [ ] Speech matches text response

**Note**: If voice doesn't work:
- Check speakers are connected
- Ensure volume is not muted
- Try reinstalling pyttsx3:
  pip install --force-reinstall pyttsx3

### Teaching AI Test
```
✓ Click "Teach AI" button
✓ Modal window opens
✓ Fill in form:
  - Category: "Test"
  - Question: "What is a test question?"
  - Answer: "This is a test answer from training."
✓ Click "Add to Knowledge Base"
✓ See success message
✓ Modal closes
```

- [ ] Modal opens correctly
- [ ] Form fields visible and editable
- [ ] Submit button works
- [ ] Success message appears
- [ ] Knowledge added (ask same question next time)

### History Test
```
✓ Click "History" button
✓ Modal window opens
✓ See previous conversations
✓ Format shows: "You: [message]" and "Bot: [response]"
✓ Timestamps visible
✓ Click close to dismiss
```

- [ ] History modal opens
- [ ] Chat history displayed
- [ ] All messages visible
- [ ] Can scroll through history

### Clear Chat Test
```
✓ Click "Clear Chat" button
✓ Confirmation dialog appears
✓ Click "OK" to confirm
✓ Chat messages disappear
✓ Only greeting message remains
```

- [ ] Warning appears before clearing
- [ ] Chat clears when confirmed
- [ ] Starting message shows
- [ ] Functionality still works after clear

---

## ⚙️ Configuration Test

### Test Default Settings
```
✓ Chat works
✓ Voice input works
✓ Voice output works
✓ Teaching works
✓ History works
```

- [ ] All default features working

### Optional: Customize Settings
```
✓ Open config.ini with text editor
✓ Review available settings
✓ Make changes (e.g., speech_speed)
✓ Save file
✓ Restart app.py
✓ Verify changes took effect
```

- [ ] Changes saved to config.ini
- [ ] App respects new settings
- [ ] No errors from configuration

---

## 💾 Data & Backup Test

### Database Creation
```
✓ After first run, look for: kashinath_knowledge.db
✓ File should be in same folder as app.py
✓ File size: ~50 KB
✓ Contains all Q&As and chat history
```

- [ ] kashinath_knowledge.db created
- [ ] File size reasonable (~50KB initially)
- [ ] File contains chat history (verify with "History" button)

### Backup Procedure
```
✓ Locate: kashinath_knowledge.db
✓ Right-click → Copy
✓ Navigate to safe location (external drive, cloud, etc.)
✓ Right-click → Paste
✓ Verify backup file exists
```

- [ ] Backup file created
- [ ] Backup file is same size as original
- [ ] Backup procedure completed

---

## 🛑 Stopping the Application

### Windows
```
✓ In command window: Press Ctrl+C
✓ Or: Close the command window
✓ Wait for server to shut down
✓ Browser can no longer access http://localhost:5000
```

### Mac/Linux
```
✓ In terminal: Press Ctrl+C
✓ Wait for server to shut down
```

- [ ] Server stops cleanly
- [ ] No hanging processes
- [ ] Port 5000 is freed

---

## 🆘 Troubleshooting Checklist

### If Python Not Found
- [ ] Install Python from https://www.python.org/
- [ ] Check "Add Python to PATH" during installation
- [ ] Restart computer
- [ ] Try again

### If Packages Won't Install
- [ ] Update pip: `pip install --upgrade pip`
- [ ] Try: `pip install --force-reinstall -r requirements.txt`
- [ ] Check internet connection
- [ ] Try again

### If Chatbot Won't Start
- [ ] Verify Python works: `python --version`
- [ ] Check port not in use: `netstat -ano | findstr :5000`
- [ ] Check for syntax errors: `python -m py_compile app.py`
- [ ] Check file permissions
- [ ] Try running as administrator (Windows)

### If Web Interface Won't Load
- [ ] Verify server is running (see "Running on..." message)
- [ ] Check URL: `http://localhost:5000` (not https)
- [ ] Try different browser
- [ ] Clear browser cache
- [ ] Check port 5000 is accessible

### If Voice Features Don't Work
- [ ] Check browser microphone permission
- [ ] Check system microphone connected
- [ ] Check volume not muted
- [ ] Try Chrome browser
- [ ] Reinstall pyttsx3: `pip install --force-reinstall pyttsx3`

### If Database Errors
- [ ] Close all instances of app
- [ ] Delete kashinath_knowledge.db
- [ ] Restart app (fresh database created)
- [ ] Check disk space available

---

## ✅ Final Verification

### System Ready?
- [ ] Python 3.8+ installed
- [ ] All packages installed
- [ ] No error messages
- [ ] Port 5000 available

### Application Working?
- [ ] App starts without errors
- [ ] Web interface loads
- [ ] Chat functionality works
- [ ] All buttons respond

### Features Complete?
- [ ] Text chat works
- [ ] Voice input works
- [ ] Voice output works
- [ ] Teaching works
- [ ] History works
- [ ] Clear chat works

### Data Safe?
- [ ] Database created
- [ ] Backup created
- [ ] Chat history saved

---

## 🎉 Launch Complete!

### Your Chatbot is Ready When:
✅ Installation complete (no errors)
✅ Application starts successfully
✅ Web interface loads in browser
✅ Can send and receive messages
✅ All features tested and working
✅ Database and backup created

### Next Steps:
1. Add institute-specific information using "Teach AI"
2. Monitor chat history for patterns
3. Improve responses over time
4. Make regular backups
5. Deploy if desired (see DEPLOYMENT.md)

---

## 📞 Need Help?

### Check These Files:
- `USER_GUIDE.md` - How to use the chatbot
- `README.md` - Technical details
- `DEPLOYMENT.md` - Deployment issues
- `INDEX.md` - File navigation guide

### Common Issues:
- Microphone not working → Check browser permissions
- Voice output not working → Check speakers and pyttsx3
- Database locked → Close other instances
- Port in use → Change port in app.py

### Support Resources:
- Flask: https://flask.palletsprojects.com/
- Python: https://www.python.org/
- scikit-learn: https://scikit-learn.org/

---

## 📝 Checklist Summary

### Before You Start
- [ ] System requirements met
- [ ] Python installed
- [ ] Internet connection available

### During Installation
- [ ] All files present
- [ ] Dependencies installed
- [ ] No error messages
- [ ] Verification passed (optional)

### After Launch
- [ ] App starts cleanly
- [ ] Web interface loads
- [ ] Chat works
- [ ] All features tested
- [ ] Database created
- [ ] Backup made

### Ongoing
- [ ] Regular backups
- [ ] Monthly updates
- [ ] Quarterly reviews
- [ ] Add new Q&As

---

**Status**: Ready to Launch! 🚀

**Everything Checked?** Go ahead and enjoy your AI Chatbot!

---

**Version**: 1.0
**Last Updated**: January 2025
**For**: Kashinath Institute of Technology and Research
