from models.CategoriaModel import CategoriaModel
from models.Database import Database

class CategoriaCtrl:
    def __init__(self):
        self.model = CategoriaModel(Database())
    
    def get_categorias(self):
        return self.model.get()