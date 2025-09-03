"""
Demo: Using the Saved Spam Classifier Model
Shows how to load and use the trained model for real-time predictions
"""

from spam_classifier import SpamClassifier

def main():
    print("=== Spam Classifier Demo ===\n")
    
    # Initialize classifier
    classifier = SpamClassifier()
    
    # Load the saved model
    try:
        classifier.load_model('best_naive_bayes_model.pkl')
        print("✅ Model loaded successfully!")
    except FileNotFoundError:
        print("❌ Model file not found. Please run spam_classifier.py first.")
        return
    
    # Interactive email classification
    print("\nEnter email text to classify (or 'quit' to exit):")
    
    while True:
        email_text = input("\nEmail: ").strip()
        
        if email_text.lower() == 'quit':
            break
        
        if not email_text:
            print("Please enter some text.")
            continue
        
        try:
            # Predict
            result = classifier.predict_single_email(email_text)
            
            # Display results
            print(f"📧 Prediction: {result['prediction']}")
            if result['confidence'] is not None:
                print(f"🎯 Confidence: {result['confidence']:.3f}")
            print(f"🧹 Cleaned text: {result['clean_text'][:100]}...")
            
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n=== Demo Complete ===")

if __name__ == "__main__":
    main()
