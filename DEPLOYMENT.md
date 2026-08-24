# Deployment Guide - Kashinath Institute AI Chatbot

## Local Deployment (Windows/Mac/Linux)

### Quick Start
1. **Install Python** (if not already installed)
   - Download from https://www.python.org/downloads/
   - Ensure "Add Python to PATH" is checked during installation

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   - **Windows**: Double-click `start.bat`
   - **Mac/Linux**: Run `python app.py` in terminal

4. **Access the Chatbot**
   - Open browser and go to `http://localhost:5000`

---

## Deployment on Cloud (Optional - Heroku)

### Prerequisites
- Heroku account (free tier available)
- Git installed on your computer

### Steps

1. **Install Heroku CLI**
   - Download from https://devcenter.heroku.com/articles/heroku-cli

2. **Create a Procfile**
   Create a file named `Procfile` (no extension) with content:
   ```
   web: python app.py
   ```

3. **Create runtime.txt**
   Create a file named `runtime.txt` with content:
   ```
   python-3.9.16
   ```

4. **Initialize Git Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

5. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

6. **Deploy**
   ```bash
   git push heroku main
   ```

7. **Access Your App**
   Your chatbot will be available at: `https://your-app-name.herokuapp.com`

---

## Deployment on Docker

### Create Dockerfile
Create a file named `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

### Build and Run Docker Image
```bash
# Build
docker build -t kashinath-chatbot .

# Run
docker run -p 5000:5000 kashinath-chatbot
```

---

## Deployment on AWS (Elastic Beanstalk)

### Prerequisites
- AWS Account
- AWS CLI installed

### Steps

1. **Install AWS Elastic Beanstalk CLI**
   ```bash
   pip install awsebcli --upgrade --user
   ```

2. **Initialize Elastic Beanstalk**
   ```bash
   eb init -p python-3.9 kashinath-chatbot --region us-east-1
   ```

3. **Create Environment**
   ```bash
   eb create kashinath-chatbot-env
   ```

4. **Deploy**
   ```bash
   eb deploy
   ```

---

## Performance Tips

### For Production Use:
1. **Use a Production Server**
   Replace `app.run()` with Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn app:app
   ```

2. **Enable Caching**
   - Cache similar queries to reduce computation
   - Use Redis for session management

3. **Database Optimization**
   - Add indexes to frequently queried columns
   - Regular database cleanup and optimization

4. **Load Balancing**
   - Use multiple server instances
   - Load balance with Nginx or Apache

---

## Security Considerations

1. **Change Secret Key**
   Edit `app.py` line with `app.config['SECRET_KEY']`:
   ```python
   app.config['SECRET_KEY'] = 'generate-a-secure-random-key-here'
   ```

2. **Enable HTTPS**
   - Use SSL certificates
   - Redirect HTTP to HTTPS

3. **Rate Limiting**
   - Install Flask-Limiter
   - Limit API endpoints

4. **Input Validation**
   - Sanitize all user inputs
   - Validate request parameters

5. **CORS Settings**
   - Restrict allowed origins
   - Use Flask-CORS extension

---

## Monitoring and Logging

### Enable Logging
```python
import logging
logging.basicConfig(filename='chatbot.log', level=logging.INFO)
```

### Monitor Health
- Check database size regularly
- Monitor chat history growth
- Track API response times

---

## Scaling Considerations

### For High Traffic:
1. **Database**
   - Migrate from SQLite to PostgreSQL
   - Use database clustering

2. **Caching**
   - Implement Redis caching
   - Cache frequently asked questions

3. **Load Balancing**
   - Use multiple app instances
   - Implement session management

4. **CDN**
   - Serve static files from CDN
   - Cache CSS, JS, images

---

## Maintenance

### Regular Tasks:
1. **Database Backup**
   - Daily backups of `kashinath_knowledge.db`
   - Keep backup copies in secure location

2. **Log Rotation**
   - Rotate logs monthly
   - Archive old logs

3. **Updates**
   - Keep dependencies updated
   - Security patches critical

4. **Testing**
   - Test with sample questions regularly
   - Monitor response accuracy

---

## Troubleshooting Deployment Issues

### Port Already in Use
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (Windows)
taskkill /PID <PID> /F
```

### Module Import Errors
```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### Database Locked
- Ensure no other instances are running
- Delete `kashinath_knowledge.db` to reset

---

## Support and Resources

- Flask Documentation: https://flask.palletsprojects.com/
- Python Official: https://www.python.org/
- Deployment Resources: https://devcenter.heroku.com/

---

**Last Updated**: January 2025
