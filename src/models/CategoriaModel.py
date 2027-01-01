import mysql.connector
from models.Database import Database

class CategoriaModel:
    def __init__(self, db: Database):
        self.db = db
    
    def get(self):
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor(dictionary=True)
            
            cursor.execute("SELECT * FROM categorias")
            return cursor.fetchall()
        
        except mysql.connector.Error as err:
            print(f"Error en get (CategoriaModel): {err}")
            return None
        
        finally:
            cursor.close()
            conn.close()