import os
import sys
from datetime import date

# Añadir el path raíz para encontrar 'core'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from core.database import SessionLocal, engine
from core.schemas import Invoice, Base
from dotenv import load_dotenv

load_dotenv()

def seed_data():
    print("Creando tablas si no existen...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Limpiar datos previos si el usuario lo desea, pero aquí solo añadiremos
        print("Insertando datos de prueba...")
        
        invoices = [
            Invoice(
                vendor_name="Finca Rosas de Cayambe A",
                invoice_date=date.today(),
                rose_variety="Freedom",
                total_stems=850,
                unit_price=0.45,
                tax_amount=45.9,
                total_amount=428.4
            ),
            Invoice(
                vendor_name="Finca El Sol B",
                invoice_date=date.today(),
                rose_variety="Explorer",
                total_stems=420,
                unit_price=0.50,
                tax_amount=25.2,
                total_amount=235.2
            ),
            Invoice(
                vendor_name="Rosas del Valle A",
                invoice_date=date.today(),
                rose_variety="Mondial",
                total_stems=150,
                unit_price=0.40,
                tax_amount=7.2,
                total_amount=67.2
            )
        ]
        
        db.add_all(invoices)
        db.commit()
        print(f"Éxito: Se han insertado {len(invoices)} facturas de prueba.")
        
    except Exception as e:
        print(f"Error al insertar datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
