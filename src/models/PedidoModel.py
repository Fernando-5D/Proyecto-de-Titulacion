import mysql.connector
from models.Database import Database
import json
from typing import Literal

class PedidoModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self, email_usuario: str = ""):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True) # type: ignore
            
            query = ["SELECT * FROM pedidos", "ORDER BY fecha DESC"]
            if email_usuario:
                query.insert(1, "WHERE email_usuario = %s")
                cursor.execute(" ".join(query), (email_usuario,))
            else: cursor.execute(" ".join(query))
            
            return cursor.fetchall() # type: ignore
        
        except mysql.connector.Error as err:
            print(f"Error en get (Pedido): {err}")
            return None
        
        finally:
            cursor.close()
            conn.close() # type: ignore
    
    def crear(self, email_usuario: str, pedido: dict[int, int]):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True) # type: ignore
            
            cursor.execute(
                "INSERT INTO pedidos (email_usuario, pedido) VALUES (%s, %s)",
                (email_usuario, json.dumps(pedido))
            )
            
            conn.commit() # type: ignore
            return True, ""
        
        except mysql.connector.Error as err:
            print(f"Error en crear (Pedido): {err}")
            return False, "Hubo un error al registrar tu pedido"
        
        finally:
            cursor.close()
            conn.close() # type: ignore
    
    def cambiar_estado(self, email_usuario: str, estado: Literal["En espera", "Preparando", "Terminado", "Entregado"]):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True) # type: ignore
            
            cursor.execute("UPDATE pedidos SET estado = %s WHERE email_usuario = %s",(estado, email_usuario))
            conn.commit() # type: ignore
            return True, ""
        except mysql.connector.Error as err:
            print(f"Error en cambiar_estado (Pedido): {err}")
            return False, "Hubo un error al actualizar el estado del pedido"
        
        finally:
            cursor.close()
            conn.close() # type: ignore