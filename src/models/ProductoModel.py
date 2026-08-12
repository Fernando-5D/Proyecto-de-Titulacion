import mysql.connector
from models.Database import Database

class ProductoModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self, campo: list[str] = [], id: list[int] = []):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True) # type: ignore
            
            query = f"SELECT {', '.join(campo) if campo else '*'} FROM productos"
            if id: 
                query += f" WHERE id IN ({', '.join(['%s'] * len(id))})"
                cursor.execute(query, tuple(id))
            else: cursor.execute(query)
            
            return cursor.fetchall() # type: ignore
        
        except mysql.connector.Error as err:
            print(f"Error en get (Producto): {err}")
            return None
        
        finally:
            cursor.close()
            conn.close() # type: ignore