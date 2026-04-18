import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

try:
    print("Intentando conectar con parámetros explícitos...")
    conn = psycopg2.connect(
        host="localhost",
        database="roseflow_ai",
        user="postgres",
        password="postgres",
        port="5432"
    )
    print("Conexión exitosa!")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
