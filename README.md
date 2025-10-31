# Spam Email Classifier

A comprehensive machine learning solution for detecting spam emails using Python, scikit-learn, and NLTK. This project implements multiple classification algorithms with advanced text preprocessing and feature extraction techniques.

## Features

- **Multiple ML Models**: Naive Bayes, SVM, and Random Forest classifiers
- **Advanced Text Preprocessing**: Tokenization, stemming, stopword removal
- **Feature Extraction**: TF-IDF vectorization with n-grams support
- **Imbalanced Data Handling**: SMOTE oversampling for better performance
- **Hyperparameter Tuning**: Grid search optimization
- **Comprehensive Evaluation**: Accuracy, precision, recall, F1-score, confusion matrices
- **Visualization**: Model comparison charts and feature importance plots
- **Model Persistence**: Save and load trained models
- **Real-time Prediction**: Classify new emails instantly

## Installation

### Prerequisites

- Python 3.7+
- pip package manager

### Setup

1. **Clone or download the project files**

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data** (if not already downloaded):
   ```bash
   python -m nltk.downloader stopwords
   python -m nltk.downloader punkt
   ```

## Usage

### Quick Start (Simple Version)

For a quick demonstration with basic functionality:

```bash
python simple_spam_classifier.py
```

This will:
- Create a sample dataset
- Train a Naive Bayes classifier
- Show model performance
- Test with sample emails
- Generate a confusion matrix visualization

### Full Implementation

For the complete implementation with all features:

```bash
python spam_classifier.py
```

This includes:
- Multiple model training and comparison
- Hyperparameter tuning
- Advanced visualizations
- Model saving/loading
- Feature importance analysis

## Project Structure

```
spam-classifier/
├── requirements.txt              # Python dependencies
├── spam_classifier.py            # Complete implementation
├── simple_spam_classifier.py     # Simplified version
├── README.md                     # This file
├── model_comparison.png          # Generated visualization
├── feature_importance.png        # Generated visualization
├── confusion_matrix.png          # Generated visualization
└── *.pkl                        # Saved model files
```

## Implementation Details

### Step 1: Environment Setup
- Install all required libraries from `requirements.txt`
- Download NLTK data for text processing

### Step 2: Data Loading
- Load dataset from CSV file or create sample data
- Handle missing values and data validation

### Step 3: Text Preprocessing
- Convert to lowercase
- Remove punctuation and special characters
- Remove stopwords
- Apply stemming (Porter Stemmer)
- Clean extra whitespace

### Step 4: Feature Extraction
- TF-IDF vectorization
- Support for n-grams (unigrams and bigrams)
- Configurable feature limits and frequency thresholds

### Step 5: Data Splitting
- Train/test split (80/20)
- Stratified sampling for balanced classes

### Step 6: Model Training
- **Naive Bayes**: Fast and effective for text classification
- **SVM**: Linear Support Vector Classifier with hyperparameter tuning
- **Random Forest**: Ensemble method with feature importance

### Step 7: Evaluation
- Classification report (precision, recall, F1-score)
- Confusion matrix visualization
- Model comparison charts

### Step 8: Model Persistence
- Save trained models and vectorizers
- Load models for prediction

## Advanced Features

### Imbalanced Data Handling
The classifier automatically detects class imbalance and applies SMOTE (Synthetic Minority Over-sampling Technique) when needed.

### Hyperparameter Tuning
Grid search optimization for SVM parameters:
- C parameter (regularization strength)
- Loss function (hinge vs squared_hinge)

### Feature Importance Analysis
Visualize the most important words/features for spam detection using Random Forest feature importances.

### N-gram Support
Capture word sequences using bigrams in addition to unigrams for better feature representation.

## Customization

### Using Your Own Dataset

1. Prepare your data in CSV format with columns:
   - `text`: Email content
   - `label`: 0 for legitimate, 1 for spam

2. Modify the data loading in `spam_classifier.py`:
   ```python
   df = classifier.load_and_preprocess_data('your_dataset.csv')
   ```

### Adjusting Parameters

- **Feature extraction**: Modify `max_features` in `extract_features()`
- **Model parameters**: Adjust hyperparameters in `train_models()`
- **Preprocessing**: Customize text cleaning in `preprocess_text()`

## Performance Tips

1. **Feature Selection**: Experiment with different `max_features` values
2. **N-grams**: Try different `ngram_range` settings
3. **Model Selection**: Compare performance across different algorithms
4. **Hyperparameter Tuning**: Use GridSearchCV for optimal parameters
5. **Data Quality**: Ensure clean, representative training data

## Troubleshooting

### Common Issues

1. **NLTK Data Not Found**:
   ```bash
   python -m nltk.downloader stopwords punkt
   ```

2. **Memory Issues**: Reduce `max_features` in TF-IDF vectorizer

3. **Poor Performance**: 
   - Check for class imbalance
   - Increase training data size
   - Try different preprocessing techniques

### Dependencies

If you encounter import errors, ensure all packages are installed:
```bash
pip install pandas numpy scikit-learn nltk matplotlib seaborn joblib imbalanced-learn
```

## Example Output

```
=== Spam Email Classifier ===

Creating sample dataset...
Dataset shape: (1000, 3)
Spam emails: 500
Legitimate emails: 500

Preprocessing text...
Extracting features using TF-IDF...
Feature matrix shape: (1000, 5000)

Training Naive Bayes...
Naive Bayes - Accuracy: 0.9850, F1-Score: 0.9852

Training SVM...
SVM - Accuracy: 0.9900, F1-Score: 0.9901

Training Random Forest...
Random Forest - Accuracy: 0.9950, F1-Score: 0.9950

=== Testing with Sample Emails ===

Email: URGENT: You've won $1,000,000! Click here to claim...
Prediction: SPAM
Confidence: 0.987

Email: Meeting scheduled for tomorrow at 2 PM. Please prepare...
Prediction: LEGITIMATE
Confidence: 0.023
```

## Deployment

This project can be easily deployed to Vercel or other cloud platforms.

### Quick Deploy to Vercel

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Deploy spam classifier"
   git push origin main
   ```

2. **Deploy**
   - Go to [vercel.com](https://vercel.com)
   - Import your GitHub repository
   - Vercel auto-detects Python
   - Click "Deploy"

That's it! Your API is live! 🎉

**Detailed guides:**
- [Quick Start Guide](QUICK_START.md) - Fastest way to deploy
- [Full Deployment Guide](DEPLOYMENT.md) - Complete instructions for all platforms

### API Endpoints (After Deployment)

- `GET /api/` - API information
- `GET /api/health` - Health check
- `POST /api/predict` - Classify a single email
- `GET /api/docs` - Interactive API documentation
- `GET /` - Web interface

### Example API Usage

```bash
curl -X POST "https://your-app.vercel.app/api/predict" \
  -H "Content-Type: application/json" \
  -d '{"email_text": "You have won $1000! Click now!"}'
```

**Response:**
```json
{
  "prediction": "SPAM",
  "confidence": 0.987,
  "clean_text": "won click",
  "status": "success"
}
```

## Contributing

Feel free to contribute improvements:
- Add new preprocessing techniques
- Implement additional ML algorithms
- Enhance visualization capabilities
- Optimize performance

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Scikit-learn for machine learning tools
- NLTK for natural language processing
- The Enron dataset community for email data
- Open source community for inspiration and tools
