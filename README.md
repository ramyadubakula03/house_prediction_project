# 🏠 House Price Prediction Using Machine Learning & FastAPI

## 📌 Project Overview

The House Price Prediction project is a Machine Learning-based application that predicts house prices based on various property features.

It uses a trained Machine Learning model integrated with **FastAPI** to provide real-time house price predictions through REST API endpoints.

## 🎯 Objectives

- Predict house prices using Machine Learning.
- Analyze important property features affecting house prices.
- Build a REST API using FastAPI.
- Provide predictions through an interactive Swagger UI.

## 🛠️ Technologies Used

- Python
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
- FastAPI
- Pydantic
- Joblib
- Uvicorn

## 📂 Project Structure

```text
House-Price-Prediction/
│
├── main.py
├── trained.py
├── house_price_model.joblib
├── requirements.txt
├── .gitignore
└── README.md
```

## 📊 Features Used for Prediction

The model accepts the following property details:

- Area (Square Feet)
- Number of Bedrooms
- Property Age
- Location
- Distance from City (KM)
- Parking Availability
- Floor Number
- Number of Bathrooms
- Property Type
- Furnishing Status

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ramyadubakula03/House-price-prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd House-price-prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv myenv
```

### 4. Activate the Environment (Windows)

```bash
myenv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Run the Application

Start the
