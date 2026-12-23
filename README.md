# 🎬 AI Movie Review Sentiment Analyzer

An AI-powered Natural Language Processing (NLP) project that analyzes movie reviews and classifies them into three sentiment categories: Positive, Neutral, and Negative.

## ✨ Project Overview

This project uses machine learning and Natural Language Processing to understand the sentiment expressed in movie reviews.

The system processes textual reviews, converts them into numerical features using TF-IDF, and predicts sentiment using Logistic Regression.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- Scikit-learn
- Google Colab
- Joblib

## ⚙️ Project Workflow

1. Dataset Loading
2. Data Exploration and Analysis
3. Missing Value Handling
4. Duplicate Removal
5. Text Cleaning
6. Stopword Removal
7. TF-IDF Vectorization
8. Train-Test Splitting
9. Logistic Regression Model Training
10. Model Evaluation
11. Sentiment Prediction
12. Model Exporting

## 🧠 Machine Learning Model

**Algorithm:** Logistic Regression

**Feature Extraction:** TF-IDF Vectorization

**Sentiment Categories:**
- Positive
- Neutral
- Negative

## 📊 Model Performance

Initial model accuracy: 80%

Dataset size: 25 reviews.

Note: The dataset is small and imbalanced. Further testing with a larger dataset is necessary to establish reliable performance.

## 📁 Project Structure

```text
AI_Movie_Review_Sentiment_Analyzer/
│
├── dataset/
├── model/
│   ├── sentiment_model.pkl
│   ├── tfidf_vectorizer.pkl
│   └── sentiment_model.json
│
├── project_info.json
└── README.md
```

## 🚀 Future Improvements

- Train using a larger movie review dataset.
- Improve sentiment classification accuracy.
- Develop an interactive web application.
- Add real-time movie review analysis.
- Improve model generalization.

## 👩‍💻 Author

Eman Yasir

GitHub: em-irza1

## 📌 Project Status

Initial machine learning implementation completed.
