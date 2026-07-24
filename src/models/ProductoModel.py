import mysql.connector
from models.Database import Database

class ProductoModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True) # type: ignore
            cursor.execute("SELECT * FROM productos")
            return cursor.fetchall() # type: ignore
        
        except mysql.connector.Error as err:
            print(f"Error en get: {err}")
            return None
        
        finally:
            cursor.close()
            conn.close() # type: ignore