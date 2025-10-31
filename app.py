"""
FastAPI Web Application for Spam Email Classifier
Deployable on Vercel or any Python hosting platform
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from spam_classifier import SpamClassifier
import os
import nltk
from typing import Optional

# Download NLTK data if not available (for serverless environments)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    # Download NLTK data to current directory for serverless compatibility
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt', quiet=True)

# Initialize FastAPI app
app = FastAPI(
    title="Spam Email Classifier API",
    description="A machine learning API to classify emails as spam or legitimate",
    version="1.0.0"
)

# Add CORS middleware to allow cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your actual domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize classifier
classifier = SpamClassifier()

# Load the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'best_naive_bayes_model.pkl')

@app.on_event("startup")
async def load_model():
    """Load the trained model when the application starts"""
    try:
        classifier.load_model(MODEL_PATH)
        print("✅ Model loaded successfully!")
    except FileNotFoundError:
        print(f"❌ Warning: Model file '{MODEL_PATH}' not found.")
        print("Please ensure the model is trained and saved before deployment.")
    except Exception as e:
        print(f"❌ Error loading model: {e}")


# Request/Response models
class EmailRequest(BaseModel):
    email_text: str


class EmailResponse(BaseModel):
    prediction: str
    confidence: Optional[float]
    clean_text: str
    status: str


@app.get("/")
async def root():
    """Root endpoint - API information"""
    return {
        "message": "Spam Email Classifier API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "root": "/",
            "health": "/health",
            "predict": "/predict",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    model_loaded = classifier.model is not None and classifier.vectorizer is not None
    return {
        "status": "healthy" if model_loaded else "unhealthy",
        "model_loaded": model_loaded,
        "message": "Model loaded and ready" if model_loaded else "Model not loaded"
    }


@app.post("/predict", response_model=EmailResponse)
async def predict_email(email_request: EmailRequest):
    """
    Predict if an email is spam or legitimate
    
    Args:
        email_request: EmailRequest object containing email_text
    
    Returns:
        EmailResponse object with prediction, confidence, and cleaned text
    
    Raises:
        HTTPException: If model is not loaded or prediction fails
    """
    # Check if model is loaded
    if classifier.model is None or classifier.vectorizer is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please ensure the model file exists."
        )
    
    # Validate input
    if not email_request.email_text or not email_request.email_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Email text cannot be empty"
        )
    
    try:
        # Make prediction
        result = classifier.predict_single_email(email_request.email_text)
        
        return EmailResponse(
            prediction=result['prediction'],
            confidence=result['confidence'],
            clean_text=result['clean_text'],
            status="success"
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )


@app.get("/predict/batch")
async def predict_batch(emails: str):
    """
    Predict multiple emails at once (semicolon-separated)
    
    Args:
        emails: Semicolon-separated list of emails
    
    Returns:
        List of predictions for each email
    """
    if classifier.model is None or classifier.vectorizer is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded"
        )
    
    email_list = [e.strip() for e in emails.split(';') if e.strip()]
    
    if not email_list:
        raise HTTPException(
            status_code=400,
            detail="No valid emails provided"
        )
    
    results = []
    for email in email_list:
        try:
            result = classifier.predict_single_email(email)
            results.append({
                "email": email[:100] + "..." if len(email) > 100 else email,
                "prediction": result['prediction'],
                "confidence": result['confidence']
            })
        except Exception as e:
            results.append({
                "email": email[:100],
                "error": str(e)
            })
    
    return {
        "status": "success",
        "total": len(email_list),
        "results": results
    }


if __name__ == "__main__":
    # For local testing
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
