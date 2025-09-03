#!/usr/bin/env python3
"""
Setup script for Spam Email Classifier
Automates installation and NLTK data download
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages from requirements.txt"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Error installing packages. Please install manually:")
        print("pip install -r requirements.txt")
        return False
    return True

def download_nltk_data():
    """Download required NLTK data"""
    print("Downloading NLTK data...")
    try:
        import nltk
        
        # Download stopwords
        try:
            nltk.data.find('corpora/stopwords')
            print("✅ Stopwords already available")
        except LookupError:
            nltk.download('stopwords')
            print("✅ Stopwords downloaded")
        
        # Download punkt tokenizer
        try:
            nltk.data.find('tokenizers/punkt')
            print("✅ Punkt tokenizer already available")
        except LookupError:
            nltk.download('punkt')
            print("✅ Punkt tokenizer downloaded")
            
    except ImportError:
        print("❌ NLTK not installed. Please install it first.")
        return False
    except Exception as e:
        print(f"❌ Error downloading NLTK data: {e}")
        return False
    
    return True

def test_installation():
    """Test if everything is working"""
    print("Testing installation...")
    try:
        # Test imports
        import pandas as pd
        import numpy as np
        import sklearn
        import nltk
        from nltk.corpus import stopwords
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.naive_bayes import MultinomialNB
        
        print("✅ All imports successful!")
        
        # Test NLTK data
        stop_words = stopwords.words('english')
        if len(stop_words) > 0:
            print("✅ NLTK data working correctly!")
        else:
            print("❌ NLTK data not working properly")
            return False
            
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False
    
    return True

def main():
    """Main setup function"""
    print("=== Spam Email Classifier Setup ===\n")
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found!")
        print("Please ensure you're in the correct directory.")
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Download NLTK data
    if not download_nltk_data():
        return
    
    # Test installation
    if not test_installation():
        return
    
    print("\n=== Setup Complete! ===")
    print("You can now run the spam classifier:")
    print("  python simple_spam_classifier.py  # Quick test")
    print("  python spam_classifier.py         # Full implementation")

if __name__ == "__main__":
    main()
