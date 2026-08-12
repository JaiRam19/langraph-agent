from datetime import datetime, timezone, timedelta

from fastapi import Request, FastAPI, status
from fastapi.responses import JSONResponse
from src.e_commerce.exceptions  import ProductNotFoundException

IST = timezone(timedelta(hours=5, minutes=30))

def product_notfound_handler(request: Request, exc: ProductNotFoundException):
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND,content={"details" : str(exc), "timestamp" : str(datetime.now(IST))})

def register_exception_handler(app: FastAPI):
    """Registers all custom exception handlers on the app instance."""
    app.add_exception_handler(ProductNotFoundException, product_notfound_handler)