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

Start the FastAPI server using:

```bash
python -m uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## 📖 API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Use the `/predict` endpoint to provide property details and receive the predicted house price.

## 📈 Sample API Response

```json
{
  "predicted_house_price_lakhs": 85.50
}
```

*Note: This is an illustrative response.*

## 💡 Key Highlights

- Machine Learning model integration.
- Real-time house price prediction.
- REST API development using FastAPI.
- Interactive API testing using Swagger UI.
- Model serialization using Joblib.

## 👩‍💻 Author

**Ramya Dubakula**

GitHub: [ramyadubakula03](https://github.com/ramyadubakula03)

---

⭐ If you find this project useful, feel free to star the repository!
