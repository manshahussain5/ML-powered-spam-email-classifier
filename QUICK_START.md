# Quick Start: Deploy to Vercel 🚀

Follow these simple steps to deploy your spam classifier to Vercel!

## Prerequisites Checklist ✅

- [ ] Python 3.7+ installed
- [ ] Trained model file exists (`best_naive_bayes_model.pkl`)
- [ ] GitHub account
- [ ] Vercel account (free)

## Step-by-Step Deployment

### Option 1: GitHub + Vercel (Recommended)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin YOUR_GITHUB_REPO_URL
   git push -u origin main
   ```

2. **Deploy to Vercel**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your GitHub repository
   - Vercel will auto-detect Python
   - Click "Deploy"

3. **Done!** 🎉
   - Your API will be live at: `https://your-app.vercel.app`
   - Frontend at: `https://your-app.vercel.app`
   - API docs at: `https://your-app.vercel.app/api/docs`

### Option 2: Vercel CLI (Advanced)

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Login**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Production**
   ```bash
   vercel --prod
   ```

## Test Your Deployment

### 1. Check Health
```bash
curl https://your-app.vercel.app/api/health
```

Should return:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "message": "Model loaded and ready"
}
```

### 2. Test Prediction
```bash
curl -X POST https://your-app.vercel.app/api/predict \
  -H "Content-Type: application/json" \
  -d '{"email_text": "WINNER!!! You won $1000! Click now!"}'
```

### 3. Use the Web Interface
Visit: `https://your-app.vercel.app`

## Project Structure

```
your-project/
├── app.py                          # FastAPI application
├── spam_classifier.py              # ML classifier
├── vercel.json                     # Vercel config
├── requirements.txt                # Dependencies
├── best_naive_bayes_model.pkl     # Trained model
├── public/
│   └── index.html                 # Web interface
└── DEPLOYMENT.md                   # Full deployment guide
```

## Quick Troubleshooting

### "Model not loaded"
- ✅ Check `best_naive_bayes_model.pkl` is in root
- ✅ File size < 50MB
- ✅ Uploaded to repository

### "Function timeout"
- ✅ Free plan: 10s timeout
- 💡 Upgrade to Pro: 60s timeout
- 💡 First request may be slower (cold start)

### "Out of memory"
- ✅ Default: 1024MB
- 💡 Check model size
- 💡 Consider Pro plan for more memory

## Next Steps

- 📖 Read [DEPLOYMENT.md](DEPLOYMENT.md) for detailed info
- 🌐 Add custom domain in Vercel settings
- 🔐 Add authentication (API keys)
- 📊 Set up monitoring
- 🎨 Customize the web interface

## Support

- Vercel Docs: https://vercel.com/docs
- FastAPI Docs: https://fastapi.tiangolo.com
- Check logs: Vercel Dashboard → Deployments → Functions

---

**That's it! You're live! 🎉**
