import mysql.connector
from models.Database import Database

class ProductoModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self, ids: list[int] | None = None):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True) # type: ignore
            
            query = "SELECT * FROM productos"
            if ids: 
                query += f" WHERE id IN ({', '.join(['%s'] * len(ids))})"
                cursor.execute(query, tuple(ids))
            else: cursor.execute(query)
            
            return cursor.fetchall() # type: ignore
        
        except mysql.connector.Error as err:
            print(f"Error en get (Producto): {err}")
            return None
        
        finally:
            cursor.close()
            conn.close() # type: ignore