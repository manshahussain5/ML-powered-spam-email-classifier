"""
Simple Spam Email Classifier
A streamlined version for quick testing and demonstration
"""

import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# NLTK imports
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
    nltk.download('punkt')

def preprocess_text(text):
    """Simple text preprocessing"""
    if pd.isna(text):
        return ""
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove punctuation
    text = re.sub(r'\W', ' ', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    words = text.split()
    words = [word for word in words if word not in stop_words and len(word) > 2]
    
    return ' '.join(words)

def create_sample_data():
    """Create sample spam and legitimate emails"""
    spam_emails = [
        "URGENT: You've won $1,000,000! Click here to claim your prize now!",
        "FREE VIAGRA! Limited time offer. Buy now and get 50% off!",
        "Make money fast! Work from home and earn $5000 per week!",
        "CONGRATULATIONS! You're our lucky winner! Claim your prize!",
        "Hot singles in your area! Meet them now!",
        "Get rich quick! Invest in our amazing opportunity!",
        "FREE iPhone! Just pay shipping and handling!",
        "Lose weight fast! Amazing results guaranteed!",
        "Make $10,000 in one day! Join our program now!",
        "FREE credit report! Check your score instantly!"
    ]
    
    legitimate_emails = [
        "Meeting scheduled for tomorrow at 2 PM. Please prepare the quarterly report.",
        "Thank you for your recent purchase. Your order has been confirmed.",
        "The project deadline has been extended to next Friday.",
        "Please review the attached documents for the upcoming presentation.",
        "Your account statement is ready. Please log in to view it.",
        "Team lunch this Friday at the new restaurant downtown.",
        "The software update is now available. Please install when convenient.",
        "Your subscription will renew automatically next month.",
        "Please complete the employee survey by the end of the week.",
        "The office will be closed for the holiday weekend."
    ]
    
    # Create more samples
    data = []
    for _ in range(50):
        for email in spam_emails:
            data.append({'text': email, 'label': 1})
        for email in legitimate_emails:
            data.append({'text': email, 'label': 0})
    
    return pd.DataFrame(data)

def main():
    print("=== Simple Spam Email Classifier ===\n")
    
    # Step 1: Create sample dataset
    print("Creating sample dataset...")
    df = create_sample_data()
    print(f"Dataset shape: {df.shape}")
    print(f"Spam emails: {df['label'].sum()}")
    print(f"Legitimate emails: {(df['label'] == 0).sum()}")
    
    # Step 2: Preprocess text
    print("\nPreprocessing text...")
    df['clean_text'] = df['text'].apply(preprocess_text)
    
    # Step 3: Feature extraction
    print("Extracting features...")
    vectorizer = TfidfVectorizer(max_features=1000)
    X = vectorizer.fit_transform(df['clean_text'])
    y = df['label']
    
    # Step 4: Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Step 5: Train model
    print("Training Naive Bayes model...")
    model = MultinomialNB()
    model.fit(X_train, y_train)
    
    # Step 6: Make predictions
    y_pred = model.predict(X_test)
    
    # Step 7: Evaluate model
    print("\n=== Model Performance ===")
    print(classification_report(y_test, y_pred))
    
    # Step 8: Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Step 9: Test with new emails
    test_emails = [
        "URGENT: You've won $1,000,000! Click here to claim your prize now!",
        "Meeting scheduled for tomorrow at 2 PM. Please prepare the quarterly report.",
        "FREE VIAGRA! Limited time offer. Buy now and get 50% off!",
        "Thank you for your recent purchase. Your order has been confirmed."
    ]
    
    print("\n=== Testing with New Emails ===")
    for email in test_emails:
        # Preprocess
        clean_email = preprocess_text(email)
        
        # Vectorize
        features = vectorizer.transform([clean_email])
        
        # Predict
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        
        print(f"\nEmail: {email[:50]}...")
        print(f"Prediction: {'SPAM' if prediction == 1 else 'LEGITIMATE'}")
        print(f"Confidence: {probability[1]:.3f}")
    
    print("\n=== Simple Classifier Complete ===")

if __name__ == "__main__":
    main()
