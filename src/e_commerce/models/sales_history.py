from sqlalchemy import Column

from ..core.database import Base
from sqlalchemy import Column, Integer, Float, ForeignKey, Date


class SalesHistory(Base):
    __tablename__ = "sales_history"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("product.id"), nullable=False)
    quantity_sold = Column(Integer, nullable=False)
    sold_price = Column(Float, nullable=False)  # price per unit at time of sale
    sale_date = Column(Date, nullable=False)