

class ProductNotFoundException(Exception):     # custom exception, like a custom RuntimeException in Java
    def __init__(self, product_id: int):
        self.product_id = product_id
        super().__init__(f"Product with id {product_id} not found")