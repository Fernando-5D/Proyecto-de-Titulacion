from models.PedidoModel import PedidoModel
from models.Database import Database
from typing import Literal

class PedidoCtrl:
    def __init__(self):
        self.model = PedidoModel(Database())
    
    def get_pedidos(self, email_usuario: str = "", estado: list[Literal["en espera", "preparando", "listo para recoger", "entregado", "cancelado"]] = []):
        return self.model.get(email_usuario, estado)
    
    def crear_pedido(self, email_usuario: str, pedido: dict[int, int]):
        return self.model.crear(email_usuario, pedido)