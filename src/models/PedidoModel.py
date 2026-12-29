import mysql.connector
from models.Database import Database
import json
from typing import Literal

class PedidoModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self, email_usuario: str = "", estado: list[Literal["Cancelado", "En espera", "Preparando", "Terminado", "Entregado"]] = []):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = ["SELECT * FROM pedidos", "ORDER BY fecha DESC"]
            last_index = placeholders = None
            params = ()
            
            if email_usuario or estado:
                if email_usuario: last_index = query.index(query[-1])
                if estado: placeholders = ", ".join(['%s'] * len(estado))
                
                query.insert(last_index, f"WHERE {'email_usuario' if email_usuario else 'estado'} {'= %s' if email_usuario else f'IN [{placeholders}]'}")
                
                if email_usuario and estado:
                    query.insert(last_index, f"AND estado IN [{placeholders}]")
                    params = (email_usuario, estado)
                else: params = (email_usuario,) if email_usuario else (estado,)
            
            cursor.execute(" ".join(query), params)
            return cursor.fetchall()
        
        except mysql.connector.Error as err:
            print(f"Error en get (PedidoModel): {err}")
            return None
        
        finally:
            cursor.close()
            conn.close()
    
    def crear(self, email_usuario: str, pedido: dict[int, int]):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            cursor.execute(
                "INSERT INTO pedidos (email_usuario, pedido) VALUES (%s, %s)",
                (email_usuario, json.dumps(pedido))
            )
            
            conn.commit()
            return True, ""
        
        except mysql.connector.Error as err:
            print(f"Error en crear (PedidoModel): {err}")
            return False, "Hubo un error al registrar tu pedido"
        
        finally:
            cursor.close()
            conn.close()
    
    def cancelar(self, id: int):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            cursor.execute("UPDATE pedidos SET estado = 'Cancelado' WHERE id = %s", (id,))
            conn.commit()
            return True, ""
        
        except mysql.connector.Error as err:
            print(f"Error en cancelar (PedidoModel): {err}")
            return False, "Hubo un error al intentar cancelar el pedido"
        
        finally:
            cursor.close()
            conn.close()