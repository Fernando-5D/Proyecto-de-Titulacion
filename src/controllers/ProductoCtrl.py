from models.ProductoModel import ProductoModel
from models.Database import Database

class ProductoCtrl:
    def __init__(self):
        self.model = ProductoModel(Database())
    
    def get_productos(self, campo: list[str] = [], id: list[int] = []):
        return self.model.get(campo, id)