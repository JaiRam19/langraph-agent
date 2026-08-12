from pydantic import BaseModel, ConfigDict
from datetime import date

class SalesHistoryResponse(BaseModel):
    id: int
    product_id: int
    quantity_sold: int
    sold_price: float
    sale_date: date

    model_config = ConfigDict(from_attributes=True)