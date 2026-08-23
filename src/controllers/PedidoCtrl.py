from models.PedidoModel import PedidoModel
from models.Database import Database
from typing import Literal

class PedidoCtrl:
    def __init__(self):
        self.model = PedidoModel(Database())
    
    def get_pedido(self, email_usuario: str = "", estado: list[Literal["Cancelado", "En espera", "Preparando", "Terminado", "Entregado"]] = []):
        return self.model.get(email_usuario, estado)
    
    def crear_pedido(self, email_usuario: str, pedido: dict[int, int]):
        return self.model.crear(email_usuario, pedido)
    
    def cambiarEstado_pedido(self, email_usuario: str, estado: Literal["En espera", "Preparando", "Terminado", "Entregado"]):
        return self.model.cambiar_estado(email_usuario, estado)