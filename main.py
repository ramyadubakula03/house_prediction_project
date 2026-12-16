from fastapi import FastAPI
from pydantic import BaseModel, Field
import numpy 
import pandas as pd
import joblib



app = FastAPI(
    title='House Price prediction'
)


model_bundle = joblib.load('house_price_model.joblib')


model = model_bundle['model']



class HouseInput(BaseModel):
    area_sqft: float = Field(gt=0)
    bedrooms: int = Field(gt=0)
    age_years:int = Field(gt=0)
    location: str
    distance_city_km:int = Field(gt=0)
    parking:int
    floor: int
    bathrooms: int = Field(gt=0)
    property_type: str
    furnishing: str


@app.get('/')

def home():
    return{
        'Welcome to House prediction API'
    }

@app.post("/predict")
def predict(data: HouseInput):

    input_data = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_data)

    return {
        "predicted_house_price_lakhs": round(float(prediction[0]), 2)
    }