from langchain.tools import tool
from sqlalchemy.orm import Session
from ..services.product_service import product_service
from ..core.database import SessionLocal
from ..schemas.product import ProductCreate

def _get_session() -> Session:
    """Agent tools don't get DB session via FastAPI's Depends(), so open one manually."""
    return SessionLocal()

@tool
def add_product_tool(name: str, description: str, price: float, category: str, quantity: int) -> str:
    """Add a new product to the catalog. Use this when the user asks to add/create a new product."""
    db = _get_session()
    try:
        product = ProductCreate(name=name, description=description, price=price, category=category, quantity=quantity)
        result = product_service.add_product(db=db, product=product)
        db.commit()
        return f"Added product '{result.name}' with id {result.id}, quantity {result.quantity}."
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


PRODUCT_TOOLS = [add_product_tool]