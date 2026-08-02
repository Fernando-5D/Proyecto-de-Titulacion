from models.ProductoModel import ProductoModel
from models.Database import Database

class ProductoCtrl:
    def __init__(self):
        self.model = ProductoModel(Database())
    
    def get_productos(self, ids: list[int] | None = None):
        return self.model.get(ids)