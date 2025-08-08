# app/ml_model/train_model.py

import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from app.database import Sales_collection  # Make sure this works

def train_model():
    # Fetch data from MongoDB
    data = list(Sales_collection.find())
    df = pd.DataFrame(data)

    # Basic preprocessing
    df['forecast_date'] = pd.to_datetime(df['forecast_date'])
    df['dayofweek'] = df['forecast_date'].dt.dayofweek

    # Encode product_id
    le = LabelEncoder()
    df['product_encoded'] = le.fit_transform(df['product_id'])

    # Features & Target
    X = df[['dayofweek', 'price', 'market_trend', 'product_encoded']]
    y = df['demand']

    # Train model
    model = LinearRegression()
    model.fit(X, y)

    # Save model
    with open("forecast_model.pkl", "wb") as f:
        pickle.dump(model, f)

    # Save encoder
    with open("label_encoder.pkl", "wb") as f:
        pickle.dump(le, f)

    print("Model training complete and saved.")

# Run only if called directly
if __name__ == "__main__":
    train_model()
