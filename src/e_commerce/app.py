from fastapi import FastAPI

from .services.seed_sales_history import seed_sales_history
from .core.database import engine, SessionLocal
from .core.exception_handler import register_exception_handler
from .routers.product_rounter import product_router
from .routers.agent_router import agent_router
from .services.product_service import product_service
from .models.product import Base

app = FastAPI()

app.include_router(product_router) # register all  /products routes
app.include_router(agent_router) #register all /agents routes
register_exception_handler(app)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
         product_service.seed_if_empty(db)
         seed_sales_history(db=db)
    finally:
        db.close()
