from pydantic import BaseModel

class SalesData(BaseModel):
    product_id: str
    date: str  # Fixed typo from 'data' to 'date'
    units_sold: int
    market_trend_index: float
    price: float

class InventoryData(BaseModel):
    product_id: str
    current_stock: int
    warehouse: str
