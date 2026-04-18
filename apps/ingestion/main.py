import os
import sys

# Añadir el path raíz para importaciones de 'core'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from apps.ingestion.vision_handler import VisionHandler
from apps.ingestion.sheets_mirror import append_to_sheets
from core.database import SessionLocal, engine
from core.schemas import Invoice, Base
from dotenv import load_dotenv

load_dotenv()

def run_ingestion_pipeline(image_path: str):
    print(f" iniciando proceso de ingesta para: {image_path}")
    
    # 1. Extracción con Vision Handler
    handler = VisionHandler()
    try:
        data = handler.extract_invoice_data(image_path)
        print(f"[OK] Datos extraídos de {data.vendor_name}")

        # 2. Guardar en Postgres (SQLAlchemy)
        Base.metadata.create_all(bind=engine) # Crea tablas si no existen
        db = SessionLocal()
        new_invoice = Invoice(
            vendor_name=data.vendor_name,
            invoice_date=data.invoice_date,
            rose_variety=data.rose_variety,
            total_stems=data.total_stems,
            unit_price=data.unit_price,
            tax_amount=data.tax_amount,
            total_amount=data.total_amount
        )
        db.add(new_invoice)
        db.commit()
        db.refresh(new_invoice)
        db.close()
        print("[OK] Guardado en PostgreSQL exitoso.")

        # 3. Mirroring a Google Sheets (Opcional por ahora)
        spreadsheet_id = os.getenv("SPREADSHEET_ID")
        if spreadsheet_id:
            append_to_sheets(spreadsheet_id, data)
            print("[OK] Copia enviada a Google Sheets.")

    except Exception as e:
        print(f"[ERROR] Error en el orquestador: {e}")

if __name__ == "__main__":
    # Prueba local
    test_image = "../../factura_prueba.png"
    if os.path.exists(test_image):
        run_ingestion_pipeline(test_image)
    else:
        print(f"[!] No se encuentra la imagen de prueba en {test_image}")
