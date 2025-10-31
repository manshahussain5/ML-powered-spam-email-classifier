# Deployment Guide: Spam Email Classifier

This guide covers deploying the Spam Email Classifier on Vercel and other platforms.

## Table of Contents
- [Prerequisites](#prerequisites)
- [Vercel Deployment](#vercel-deployment)
- [Alternative Platforms](#alternative-platforms)
- [Testing the API](#testing-the-api)
- [Troubleshooting](#troubleshooting)

## Prerequisites

Before deploying, ensure you have:
1. ✅ Trained model file (`best_naive_bayes_model.pkl`)
2. ✅ All dependencies in `requirements.txt`
3. ✅ A Vercel account (for Vercel deployment)

## Vercel Deployment

### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

### Step 2: Login to Vercel
```bash
vercel login
```

### Step 3: Prepare Your Project

Make sure your project structure looks like this:
```
your-project/
├── app.py                  # FastAPI application
├── api/
│   └── index.py           # Vercel entry point
├── spam_classifier.py     # ML classifier class
├── vercel.json            # Vercel configuration
├── requirements.txt       # Python dependencies
├── best_naive_bayes_model.pkl  # Trained model
└── README.md
```

### Step 4: Deploy
```bash
vercel
```

Follow the prompts to:
- Link to existing project or create new
- Set up project settings
- Deploy

### Step 5: Production Deployment
```bash
vercel --prod
```

### Important Notes for Vercel

⚠️ **Serverless Function Limitations**:
- **Cold starts**: First request may take longer (3-10 seconds)
- **Memory**: Default 1024MB limit
- **Timeout**: 10 seconds (Hobby), 60 seconds (Pro)
- **File size**: Model files must be under deployment limits

💡 **Optimization Tips**:
1. **Model Size**: Keep model files under 50MB if possible
2. **Caching**: Use Vercel's edge caching for faster responses
3. **Upgrade Plan**: Consider Pro plan for better performance

## Alternative Platforms

### Heroku

1. Install Heroku CLI
2. Create a `Procfile`:
   ```
   web: uvicorn app:app --host 0.0.0.0 --port $PORT
   ```
3. Deploy:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Railway

1. Connect your GitHub repository
2. Add start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
3. Deploy automatically

### AWS Lambda

Use Mangum adapter:
```bash
pip install mangum
```

Update `app.py`:
```python
from mangum import Mangum

handler = Mangum(app)
```

### Google Cloud Run

1. Create `Dockerfile`:
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
   ```
2. Build and deploy:
   ```bash
   gcloud builds submit --tag gcr.io/PROJECT_ID/app
   gcloud run deploy --image gcr.io/PROJECT_ID/app
   ```

## Testing the API

### Local Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
# or
uvicorn app:app --reload
```

### Test Endpoints

**Health Check:**
```bash
curl http://localhost:8000/health
```

**Single Prediction:**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"email_text": "WINNER!!! You have won $1000! Click here now!"}'
```

**Batch Prediction:**
```bash
curl "http://localhost:8000/predict/batch?emails=Free offer!;Meeting tomorrow at 3pm"
```

### API Documentation

Once deployed, visit:
- **Interactive Docs**: `https://your-domain.vercel.app/docs`
- **Alternative Docs**: `https://your-domain.vercel.app/redoc`
- **OpenAPI JSON**: `https://your-domain.vercel.app/openapi.json`

## Troubleshooting

### Common Issues

#### 1. Model Not Loading
**Error**: `Model not loaded`

**Solution**:
- Ensure `best_naive_bayes_model.pkl` is in the root directory
- Check file permissions
- Verify model file isn't corrupted

#### 2. NLTK Data Error
**Error**: `LookupError: stopwords`

**Solution**:
```python
# Add to app.py (already included)
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

#### 3. Timeout Issues
**Error**: `Function execution timed out`

**Solution**:
- Use Pro plan on Vercel (60s timeout)
- Optimize model loading
- Consider caching predictions
- Use faster model (Naive Bayes is good choice)

#### 4. Memory Issues
**Error**: `Out of memory`

**Solution**:
- Reduce model complexity
- Use smaller feature set
- Upgrade Vercel plan for more memory

#### 5. Import Errors
**Error**: `ModuleNotFoundError`

**Solution**:
```bash
# Verify all dependencies
pip install -r requirements.txt
pip freeze > requirements.txt
```

### Environment Variables

Add to Vercel project settings if needed:
```bash
PYTHONUNBUFFERED=1
NLTK_DATA=/tmp/nltk_data
```

### Monitoring

**Vercel Analytics**:
- Monitor request latency
- Track error rates
- View function logs

**Health Check Setup**:
Set up external monitoring on `/health` endpoint:
```
https://your-domain.vercel.app/health
```

## API Usage Examples

### Python Client

```python
import requests

api_url = "https://your-domain.vercel.app/predict"

email = "URGENT: Claim your prize now!"
response = requests.post(api_url, json={"email_text": email})
result = response.json()

print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']}")
```

### JavaScript/Node.js

```javascript
const axios = require('axios');

const classifyEmail = async (emailText) => {
  const response = await axios.post(
    'https://your-domain.vercel.app/predict',
    { email_text: emailText }
  );
  return response.data;
};

// Usage
classifyEmail("Free money now!")
  .then(result => console.log(result));
```

### cURL

```bash
curl -X POST "https://your-domain.vercel.app/predict" \
  -H "Content-Type: application/json" \
  -d '{"email_text": "Meeting at 3pm tomorrow"}'
```

## Security Best Practices

1. **Rate Limiting**: Implement rate limiting for production
2. **Authentication**: Add API keys or OAuth
3. **CORS**: Restrict origins in production
4. **Input Validation**: Already implemented in FastAPI
5. **HTTPS**: Always use HTTPS in production (automatically on Vercel)

## Cost Considerations

### Vercel Pricing
- **Hobby**: Free for personal projects
- **Pro**: $20/month per member
  - 100GB bandwidth
  - 60s function timeout
  - Better performance

### Optimize Costs
1. Cache predictions for common queries
2. Use edge caching
3. Implement CDN for static assets
4. Monitor bandwidth usage

## Next Steps

- [ ] Set up custom domain
- [ ] Add authentication
- [ ] Implement rate limiting
- [ ] Set up monitoring
- [ ] Add logging service
- [ ] Create frontend interface

## Support

For issues or questions:
- Check Vercel documentation: https://vercel.com/docs
- Review FastAPI docs: https://fastapi.tiangolo.com
- Check project README.md

---

**Happy Deploying! 🚀**
