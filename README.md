# Product Intelligence Platform

An end-to-end Machine Learning and NLP platform designed to improve product catalog management in e-commerce environments.

---

## Overview

Managing large product catalogs across multiple vendors, suppliers and marketplaces introduces challenges such as:

- Duplicate products
- Inconsistent product names
- Incorrect categorization
- Poor product discoverability

This platform helps solve those problems through automated product intelligence capabilities.

---

## Features

### Product Classification

Automatically predicts the category of a product based on its title.

Example:

Input:

Apple iPhone 14 Pro Max 256GB

Output:

Mobile Phones

Model Performance:

- Accuracy: 95.37%
- Precision: 95.40%
- Recall: 95.37%
- F1 Score: 95.36%

---

### Product Search

Find similar products using TF-IDF vectorization and cosine similarity.

Example:

Search:

Apple iPhone 8 Plus

Results:

- Apple iPhone 8 Plus 64GB Silver
- Apple iPhone 8 Plus 64 GB Space Gray
- Apple MQ8N2B/A iPhone 8 Plus

---

### Product Matching

Compare two products to estimate whether they represent the same item.

Example:

Product A:

Apple iPhone 8 Plus 64GB Silver

Product B:

Apple iPhone 8 Plus 64 GB Space Gray

Similarity:

96.8%

---

### Product Clustering

Group related products using Machine Learning techniques.

Current algorithm:

- K-Means Clustering

Future improvements:

- HDBSCAN
- Sentence Transformers

---

### Dashboard

Interactive Streamlit dashboard including:

- EDA
- Product Classification
- Product Search
- Product Matching
- Clustering
- Model Metrics

---

### API

FastAPI backend exposing prediction endpoints.

Example:

POST /predict-category

```json
{
  "title": "Apple iPhone 14 Pro Max"
}
```

Response:

```json
{
  "category": "Mobile Phones",
  "confidence": 0.9567
}
```

---

## Architecture

```text
          Streamlit Dashboard
                    |
                    v
              FastAPI Backend
                    |
                    v
         Product Intelligence Engine
           (ML & NLP Models)
                    |
                    v
                 SQLite
```

---

## Technology Stack

- Python
- Scikit-Learn
- Pandas
- NumPy
- FastAPI
- Streamlit
- SQLite
- Plotly
- Joblib
- Git

---

## Dataset

UCI Machine Learning Repository

Product Classification and Clustering Dataset

Dataset Statistics:

- 35,311 products
- 10 product categories
- 306 merchants
- 13,233 product clusters

---

## Future Improvements

- Sentence Transformers
- Semantic Search
- HDBSCAN Clustering
- Model Registry
- Docker Deployment
- Azure Deployment

---

## Author

Carlos Ruiz Guerrero 

LinkedIn: https://www.linkedin.com/in/carlosruizguerrero/