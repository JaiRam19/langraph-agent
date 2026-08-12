from sqlalchemy.orm import Session

from ..models.product import Product
from ..schemas.product import ProductCreate, ProductUpdate


class ProductRepository:

    def get_all_products(self, db: Session):
        return db.query(Product).all()

    def get_product_by_id(self, db: Session, id: int):
        return db.query(Product).filter(Product.id == id).first()

    def get_products_count(self, db: Session):
        return db.query(Product).count()

    def create_product(self, db: Session, product: ProductCreate):
        db_product = Product(**product.dict()) # convert Pydantic Product -> SQLAlchemy entity Product
        db.add(db_product)  # stage insert
        db.commit() # save to DB
        db.refresh(db_product) # reload from DB (gets generated id)
        return db_product

    def update_product(self, db: Session, db_product: Product, product: ProductUpdate):
        for key, value in product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
        return db_product

    def delete_product(self, db:Session, db_product: Product):
        db.delete(db_product)
        db.commit()


# singleton instance, reused across the app
product_repository = ProductRepository()


