import mysql.connector
from models.Database import Database
import json
from typing import Literal

class PedidoModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self, email_usuario: str | None = None, estado: str | list[Literal["en espera", "preparando", "listo para recoger", "entregado", "cancelado"]] | None = None):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            query = ["SELECT * FROM pedidos", "ORDER BY fecha DESC"]
            params = []
            
            if email_usuario: 
                query.insert(-1, "WHERE email_usuario = %s")
                params.append(email_usuario)
                
            if estado:
                estado_tmp = list(set(estado)) if isinstance(estado, list) else None
                query.insert(-1, f"{"AND" if email_usuario else "WHERE"} " +
                    "estado = %s" if isinstance(estado, str)
                    else f"estado IN ({", ".join(["%s"] * len(estado_tmp))})"
                )
                
                if isinstance(estado, str): params.append(estado)
                else: params.extend(estado)
            
            cursor.execute(" ".join(query), tuple(params))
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