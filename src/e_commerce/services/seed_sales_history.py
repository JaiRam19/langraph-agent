from datetime import date
from ..models.sales_history import SalesHistory
from sqlalchemy.orm import Session



SEED_SALES_HISTORY = [
    SalesHistory(product_id=1, quantity_sold=40, sold_price=2100.00, sale_date=date(2026, 5, 1)),
    SalesHistory(product_id=1, quantity_sold=55, sold_price=2150.00, sale_date=date(2026, 6, 1)),
    SalesHistory(product_id=1, quantity_sold=30, sold_price=2200.35, sale_date=date(2026, 7, 1)),
    SalesHistory(product_id=2, quantity_sold=10, sold_price=218000.00, sale_date=date(2026, 5, 1)),
    SalesHistory(product_id=2, quantity_sold=8,  sold_price=220000.00, sale_date=date(2026, 6, 1)),
    SalesHistory(product_id=2, quantity_sold=12, sold_price=222300.35, sale_date=date(2026, 7, 1)),
]

def seed_sales_history(db: Session):
    count = db.query(SalesHistory).count()
    if count == 0:
        db.add_all(SEED_SALES_HISTORY)
        db.commit()