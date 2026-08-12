from sqlalchemy.orm import Session
from ..repository.product_repository import product_repository
from ..schemas.product import ProductCreate, ProductUpdate
from ..exceptions import ProductNotFoundException

# seed data — only inserted once, when table is empty
from ..schemas.product import ProductCreate

SEED_PRODUCTS = [
    ProductCreate(name="iPhone 15", description="Apple smartphone with A16 chip", price=69999.00, category="Electronics", quantity=25),
    ProductCreate(name="Samsung Galaxy S24", description="Flagship Android phone with AI features", price=64999.00, category="Electronics", quantity=30),
    ProductCreate(name="Dell XPS 13", description="Compact ultrabook laptop", price=98999.00, category="Electronics", quantity=15),
    ProductCreate(name="Sony WH-1000XM5", description="Noise cancelling wireless headphones", price=29999.00, category="Electronics", quantity=40),
    ProductCreate(name="Nike Air Max 270", description="Men's running shoes", price=8999.00, category="Footwear", quantity=60),
    ProductCreate(name="Levi's 511 Jeans", description="Slim fit denim jeans", price=2999.00, category="Apparel", quantity=100),
    ProductCreate(name="Instant Pot Duo", description="7-in-1 electric pressure cooker", price=7499.00, category="Home & Kitchen", quantity=20),
    ProductCreate(name="Kindle Paperwhite", description="Waterproof e-reader with backlight", price=13999.00, category="Electronics", quantity=35),
    ProductCreate(name="Yoga Mat Pro", description="Non-slip 6mm exercise mat", price=1499.00, category="Sports & Fitness", quantity=80),
    ProductCreate(name="Philips Air Fryer", description="4.1L digital air fryer", price=6999.00, category="Home & Kitchen", quantity=25),
]

class ProductService:

    def seed_if_empty(self, db: Session):
        if product_repository.get_products_count(db) == 0:            # only seed if table is truly empty
            for product in SEED_PRODUCTS:
                product_repository.create_product(db, product)

    def get_all_products(self, db: Session):
        return product_repository.get_all_products(db)

    def get_product_by_id(self, db: Session, product_id: int):
        db_product = product_repository.get_product_by_id(db, product_id)
        if not db_product:
            raise ProductNotFoundException(product_id)     # raise instead of returning a string
        return db_product

    def add_product(self, db: Session, product: ProductCreate):
        return product_repository.create_product(db, product)

    def update_product(self, db: Session, product_id: int, product: ProductUpdate):
        db_product = product_repository.get_product_by_id(db, product_id)
        if not db_product:
            raise ProductNotFoundException(product_id)
        return product_repository.update_product(db, db_product, product)

    def delete_product(self, db: Session, product_id: int):
        db_product = product_repository.get_product_by_id(db, product_id)
        if not db_product:
            raise ProductNotFoundException(product_id)
        product_repository.delete_product(db, db_product)


product_service = ProductService()   # singleton instance