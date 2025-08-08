from fastapi import APIRouter, Query
from datetime import datetime
from app.ml_model.predictor import predict_demand

router = APIRouter()

@router.api_route("/forecast/", methods=["GET", "POST"])
def forecast(
    product_id: str,
    date: str = Query(..., description="Date in YYYY-MM-DD format"),
    market_trend_index: float = Query(...),
    price: float = Query(...)
):
    # Try parsing the date, handle wrong formats gracefully
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return {"error": f"Invalid date format: '{date}'. Please use YYYY-MM-DD."}

    # Convert date to day of year
    day_of_year = date_obj.timetuple().tm_yday

    # Call your prediction model
    forecast_value = predict_demand(day_of_year, market_trend_index, price)
    optimized_inventory = round(forecast_value * 1.1)

    return {
        "product_id": product_id,
        "forecasted_demand": forecast_value,
        "optimized_inventory": optimized_inventory
    }
