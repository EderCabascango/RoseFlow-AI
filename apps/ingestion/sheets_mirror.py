import google.auth
from googleapiclient.discovery import build
from core.schemas import InvoiceData

def append_to_sheets(spreadsheet_id: str, invoice_data: InvoiceData):
    """Refactor del código original para manejar el volcado a Google Sheets"""
    credentials, _ = google.auth.default()
    service = build('sheets', 'v4', credentials=credentials)
    
    values = [[
        invoice_data.invoice_date,
        invoice_data.vendor_name,
        invoice_data.rose_variety,
        invoice_data.total_stems,
        invoice_data.unit_price,
        invoice_data.tax_amount,
        invoice_data.total_amount
    ]]
    
    try:
        result = service.spreadsheets().values().append(
            spreadsheetId=spreadsheet_id,
            range='Sheet1!A1',
            valueInputOption='USER_ENTERED',
            body={'values': values}
        ).execute()
        return True
    except Exception as e:
        print(f"❌ Error en Sheets Mirror: {e}")
        return False
