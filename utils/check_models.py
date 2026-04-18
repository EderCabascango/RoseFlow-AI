import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

print("🔍 Listando todos los modelos disponibles en tu cuenta...")
try:
    # Listamos sin filtros para ver qué nombres exactos nos da la API
    for m in client.models.list():
        print(f"📍 ID: {m.name}")
except Exception as e:
    print(f"❌ Error al conectar con la API: {e}")
    print("👉 Verifica que tu GOOGLE_API_KEY en el archivo .env sea correcta.")