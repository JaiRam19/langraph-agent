from sqlalchemy import Column, Integer, String, Float
from ..core.database import Base

#Base = declarative_base()

class Product(Base):
    __tablename__ = "product"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    category = Column(String)
    quantity = Column(Integer)