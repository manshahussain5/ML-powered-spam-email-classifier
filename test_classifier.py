"""
Test script for Spam Email Classifier
Quick verification that everything works correctly
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import pandas as pd
        import numpy as np
        import sklearn
        import nltk
        from nltk.corpus import stopwords
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.naive_bayes import MultinomialNB
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import classification_report
        import matplotlib.pyplot as plt
        import seaborn as sns
        import joblib
        
        print("✅ All imports successful!")
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_nltk_data():
    """Test if NLTK data is available"""
    print("Testing NLTK data...")
    
    try:
        from nltk.corpus import stopwords
        stop_words = stopwords.words('english')
        
        if len(stop_words) > 0:
            print(f"✅ NLTK stopwords available ({len(stop_words)} words)")
            return True
        else:
            print("❌ NLTK stopwords empty")
            return False
            
    except Exception as e:
        print(f"❌ NLTK data error: {e}")
        return False

def test_simple_classifier():
    """Test the simple classifier"""
    print("Testing simple classifier...")
    
    try:
        # Import the simple classifier functions
        from simple_spam_classifier import preprocess_text, create_sample_data
        
        # Test preprocessing
        test_text = "URGENT: You've won $1,000,000! Click here NOW!"
        processed = preprocess_text(test_text)
        
        if processed and len(processed) > 0:
            print("✅ Text preprocessing working")
        else:
            print("❌ Text preprocessing failed")
            return False
        
        # Test data creation
        df = create_sample_data()
        
        if len(df) > 0 and 'text' in df.columns and 'label' in df.columns:
            print(f"✅ Sample data creation working ({len(df)} samples)")
            return True
        else:
            print("❌ Sample data creation failed")
            return False
            
    except Exception as e:
        print(f"❌ Simple classifier test failed: {e}")
        return False

def test_full_classifier():
    """Test the full classifier"""
    print("Testing full classifier...")
    
    try:
        from spam_classifier import SpamClassifier
        
        # Create classifier instance
        classifier = SpamClassifier()
        
        # Test preprocessing
        test_text = "FREE VIAGRA! Limited time offer!"
        processed = classifier.preprocess_text(test_text)
        
        if processed and len(processed) > 0:
            print("✅ Full classifier preprocessing working")
        else:
            print("❌ Full classifier preprocessing failed")
            return False
        
        # Test sample dataset creation
        df = classifier.create_sample_dataset(100)
        
        if len(df) > 0:
            print(f"✅ Full classifier data creation working ({len(df)} samples)")
            return True
        else:
            print("❌ Full classifier data creation failed")
            return False
            
    except Exception as e:
        print(f"❌ Full classifier test failed: {e}")
        return False

def run_quick_test():
    """Run a quick end-to-end test"""
    print("Running quick end-to-end test...")
    
    try:
        from simple_spam_classifier import main as simple_main
        
        # This will run the full simple classifier pipeline
        print("Running simple classifier...")
        simple_main()
        
        print("✅ End-to-end test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ End-to-end test failed: {e}")
        return False

def main():
    """Main test function"""
    print("=== Spam Email Classifier Test Suite ===\n")
    
    tests = [
        ("Import Test", test_imports),
        ("NLTK Data Test", test_nltk_data),
        ("Simple Classifier Test", test_simple_classifier),
        ("Full Classifier Test", test_full_classifier),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
        print()
    
    print(f"=== Test Results: {passed}/{total} tests passed ===")
    
    if passed == total:
        print("🎉 All tests passed! The spam classifier is ready to use.")
        print("\nYou can now run:")
        print("  python simple_spam_classifier.py  # Quick demonstration")
        print("  python spam_classifier.py         # Full implementation")
    else:
        print("❌ Some tests failed. Please check the installation.")
        print("Try running: python setup.py")

if __name__ == "__main__":
    main()
