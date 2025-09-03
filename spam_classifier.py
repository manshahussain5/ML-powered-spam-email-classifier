"""
Spam Email Classifier
A comprehensive implementation using scikit-learn and NLTK
"""

import pandas as pd
import numpy as np
import re
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# NLTK imports
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Scikit-learn imports
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.pipeline import Pipeline

# Imbalanced learning
from imblearn.over_sampling import SMOTE

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
    nltk.download('punkt')

class SpamClassifier:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.stemmer = PorterStemmer()
        self.vectorizer = None
        self.model = None
        self.feature_names = None
        
    def preprocess_text(self, text):
        """
        Preprocess text: lowercase, remove punctuation, stem words, remove stopwords
        """
        if pd.isna(text):
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation and special characters
        text = re.sub(r'\W', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Tokenize and process words
        words = word_tokenize(text)
        
        # Remove stopwords and stem
        processed_words = []
        for word in words:
            if word not in self.stop_words and len(word) > 2:
                stemmed_word = self.stemmer.stem(word)
                processed_words.append(stemmed_word)
        
        return ' '.join(processed_words)
    
    def create_sample_dataset(self, n_samples=1000):
        """
        Create a sample dataset for demonstration purposes
        """
        np.random.seed(42)
        
        # Sample spam emails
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
        
        # Sample legitimate emails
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
        
        # Generate more samples by adding variations
        spam_samples = []
        legitimate_samples = []
        
        for _ in range(n_samples // 2):
            # Spam variations
            spam_template = np.random.choice(spam_emails)
            spam_samples.append(spam_template + " " + " ".join(np.random.choice([
                "ACT NOW!", "LIMITED TIME!", "DON'T MISS OUT!", "EXCLUSIVE OFFER!",
                "FREE TRIAL!", "MONEY BACK GUARANTEE!", "NO RISK!", "INSTANT ACCESS!"
            ], size=np.random.randint(1, 4))))
            
            # Legitimate variations
            legitimate_template = np.random.choice(legitimate_emails)
            legitimate_samples.append(legitimate_template + " " + " ".join(np.random.choice([
                "Best regards,", "Thank you,", "Sincerely,", "Regards,",
                "Please let me know if you have any questions.",
                "Looking forward to hearing from you.",
                "Have a great day!"
            ], size=np.random.randint(1, 3))))
        
        # Create DataFrame
        data = []
        for email in spam_samples:
            data.append({'text': email, 'label': 1})  # 1 for spam
        for email in legitimate_samples:
            data.append({'text': email, 'label': 0})  # 0 for legitimate
        
        df = pd.DataFrame(data)
        return df
    
    def load_and_preprocess_data(self, file_path=None):
        """
        Load and preprocess the dataset
        """
        if file_path:
            print(f"Loading dataset from {file_path}")
            df = pd.read_csv(file_path)
        else:
            print("Creating sample dataset...")
            df = self.create_sample_dataset(1000)
        
        print(f"Dataset shape: {df.shape}")
        print(f"Spam emails: {df['label'].sum()}")
        print(f"Legitimate emails: {(df['label'] == 0).sum()}")
        
        # Preprocess text
        print("Preprocessing text...")
        df['clean_text'] = df['text'].apply(self.preprocess_text)
        
        return df
    
    def extract_features(self, df, max_features=5000, use_ngrams=True):
        """
        Extract features using TF-IDF vectorization
        """
        print("Extracting features using TF-IDF...")
        
        if use_ngrams:
            self.vectorizer = TfidfVectorizer(
                max_features=max_features,
                ngram_range=(1, 2),  # Use unigrams and bigrams
                min_df=2,  # Minimum document frequency
                max_df=0.95  # Maximum document frequency
            )
        else:
            self.vectorizer = TfidfVectorizer(max_features=max_features)
        
        X = self.vectorizer.fit_transform(df['clean_text'])
        y = df['label']
        
        self.feature_names = self.vectorizer.get_feature_names_out()
        print(f"Feature matrix shape: {X.shape}")
        
        return X, y
    
    def handle_imbalanced_data(self, X, y):
        """
        Handle imbalanced dataset using SMOTE
        """
        print("Checking for class imbalance...")
        class_counts = Counter(y)
        print(f"Class distribution: {class_counts}")
        
        if len(class_counts) == 2:
            ratio = min(class_counts.values()) / max(class_counts.values())
            if ratio < 0.3:  # If minority class is less than 30% of majority
                print("Applying SMOTE to balance classes...")
                smote = SMOTE(random_state=42)
                X_balanced, y_balanced = smote.fit_resample(X, y)
                print(f"Balanced class distribution: {Counter(y_balanced)}")
                return X_balanced, y_balanced
        
        return X, y
    
    def train_models(self, X_train, y_train, X_test, y_test):
        """
        Train multiple models and compare their performance
        """
        models = {
            'Naive Bayes': MultinomialNB(),
            'SVM': LinearSVC(random_state=42),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            
            # Train the model
            model.fit(X_train, y_train)
            
            # Make predictions
            y_pred = model.predict(X_test)
            
            # Calculate metrics
            accuracy = accuracy_score(y_test, y_pred)
            report = classification_report(y_test, y_pred, output_dict=True)
            
            results[name] = {
                'model': model,
                'accuracy': accuracy,
                'precision': report['1']['precision'],
                'recall': report['1']['recall'],
                'f1_score': report['1']['f1-score'],
                'predictions': y_pred
            }
            
            print(f"{name} - Accuracy: {accuracy:.4f}, F1-Score: {report['1']['f1-score']:.4f}")
        
        return results
    
    def hyperparameter_tuning(self, X_train, y_train):
        """
        Perform hyperparameter tuning for the best model
        """
        print("\nPerforming hyperparameter tuning...")
        
        # SVM with GridSearchCV
        svm_params = {
            'C': [0.1, 1, 10, 100],
            'loss': ['hinge', 'squared_hinge']
        }
        
        svm_grid = GridSearchCV(
            LinearSVC(random_state=42),
            svm_params,
            cv=5,
            scoring='f1',
            n_jobs=-1
        )
        
        svm_grid.fit(X_train, y_train)
        print(f"Best SVM parameters: {svm_grid.best_params_}")
        print(f"Best SVM score: {svm_grid.best_score_:.4f}")
        
        return svm_grid.best_estimator_
    
    def visualize_results(self, results, y_test):
        """
        Create visualizations for model comparison and confusion matrices
        """
        # Model comparison
        n_models = len(results)
        fig, axes = plt.subplots(2, n_models, figsize=(5*n_models, 10))
        
        # If only one model, make axes 2D
        if n_models == 1:
            axes = axes.reshape(2, 1)
        
        # Performance comparison
        model_names = list(results.keys())
        accuracies = [results[name]['accuracy'] for name in model_names]
        f1_scores = [results[name]['f1_score'] for name in model_names]
        
        x = range(len(model_names))
        width = 0.35
        
        axes[0, 0].bar([i - width/2 for i in x], accuracies, width, label='Accuracy', color='skyblue')
        axes[0, 0].bar([i + width/2 for i in x], f1_scores, width, label='F1-Score', color='lightgreen')
        axes[0, 0].set_title('Model Performance Comparison')
        axes[0, 0].set_ylabel('Score')
        axes[0, 0].set_xticks(x)
        axes[0, 0].set_xticklabels(model_names)
        axes[0, 0].legend()
        axes[0, 0].set_ylim(0, 1)
        
        # Confusion matrices
        for i, (name, result) in enumerate(results.items()):
            cm = confusion_matrix(y_test, result['predictions'])
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[1, i])
            axes[1, i].set_title(f'{name} Confusion Matrix')
            axes[1, i].set_xlabel('Predicted')
            axes[1, i].set_ylabel('Actual')
        
        plt.tight_layout()
        plt.savefig('model_comparison.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def visualize_important_features(self, model, top_n=20):
        """
        Visualize the most important features for spam detection
        """
        if hasattr(model, 'feature_importances_'):
            # For Random Forest
            importances = model.feature_importances_
        elif hasattr(model, 'coef_'):
            # For SVM
            importances = np.abs(model.coef_[0])
        else:
            print("Model doesn't support feature importance visualization")
            return
        
        # Get top features
        top_indices = np.argsort(importances)[-top_n:]
        top_features = [self.feature_names[i] for i in top_indices]
        top_importances = [importances[i] for i in top_indices]
        
        plt.figure(figsize=(12, 8))
        plt.barh(range(len(top_features)), top_importances)
        plt.yticks(range(len(top_features)), top_features)
        plt.xlabel('Feature Importance')
        plt.title(f'Top {top_n} Most Important Features for Spam Detection')
        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def save_model(self, model, filename='spam_classifier_model.pkl'):
        """
        Save the trained model and vectorizer
        """
        model_data = {
            'model': model,
            'vectorizer': self.vectorizer,
            'feature_names': self.feature_names
        }
        joblib.dump(model_data, filename)
        print(f"Model saved as {filename}")
    
    def load_model(self, filename='spam_classifier_model.pkl'):
        """
        Load a saved model
        """
        model_data = joblib.load(filename)
        self.model = model_data['model']
        self.vectorizer = model_data['vectorizer']
        self.feature_names = model_data['feature_names']
        print(f"Model loaded from {filename}")
    
    def predict_single_email(self, email_text):
        """
        Predict if a single email is spam or not
        """
        if self.model is None or self.vectorizer is None:
            raise ValueError("Model not loaded. Please load or train a model first.")
        
        # Preprocess the email
        clean_text = self.preprocess_text(email_text)
        
        # Vectorize
        features = self.vectorizer.transform([clean_text])
        
        # Predict
        prediction = self.model.predict(features)[0]
        probability = self.model.predict_proba(features)[0] if hasattr(self.model, 'predict_proba') else None
        
        return {
            'prediction': 'SPAM' if prediction == 1 else 'LEGITIMATE',
            'confidence': probability[1] if probability is not None else None,
            'clean_text': clean_text
        }

def main():
    """
    Main function to run the complete spam classification pipeline
    """
    print("=== Spam Email Classifier ===\n")
    
    # Initialize classifier
    classifier = SpamClassifier()
    
    # Step 1: Load and preprocess data
    df = classifier.load_and_preprocess_data()
    
    # Step 2: Extract features
    X, y = classifier.extract_features(df, max_features=5000, use_ngrams=True)
    
    # Step 3: Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Step 4: Handle imbalanced data
    X_train_balanced, y_train_balanced = classifier.handle_imbalanced_data(X_train, y_train)
    
    # Step 5: Train models
    results = classifier.train_models(X_train_balanced, y_train_balanced, X_test, y_test)
    
    # Step 6: Hyperparameter tuning
    best_svm = classifier.hyperparameter_tuning(X_train_balanced, y_train_balanced)
    
    # Step 7: Visualize results
    classifier.visualize_results(results, y_test)
    
    # Step 8: Visualize important features (using Random Forest)
    rf_model = results['Random Forest']['model']
    classifier.visualize_important_features(rf_model, top_n=20)
    
    # Step 9: Save the best model
    best_model_name = max(results.keys(), key=lambda x: results[x]['f1_score'])
    best_model = results[best_model_name]['model']
    classifier.save_model(best_model, f'best_{best_model_name.lower().replace(" ", "_")}_model.pkl')
    
    # Set the best model for prediction
    classifier.model = best_model
    
    # Step 10: Test with sample emails
    test_emails = [
        "URGENT: You've won $1,000,000! Click here to claim your prize now!",
        "Meeting scheduled for tomorrow at 2 PM. Please prepare the quarterly report.",
        "FREE VIAGRA! Limited time offer. Buy now and get 50% off!",
        "Thank you for your recent purchase. Your order has been confirmed."
    ]
    
    print("\n=== Testing with Sample Emails ===")
    for email in test_emails:
        result = classifier.predict_single_email(email)
        print(f"\nEmail: {email[:50]}...")
        print(f"Prediction: {result['prediction']}")
        if result['confidence']:
            print(f"Confidence: {result['confidence']:.3f}")
    
    print("\n=== Pipeline Complete ===")

if __name__ == "__main__":
    main()
