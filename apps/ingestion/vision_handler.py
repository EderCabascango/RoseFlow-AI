import os
import json
from google import genai
from google.genai import types
from core.schemas import InvoiceData

class VisionHandler:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model_id = 'gemini-2.5-flash'

    def extract_invoice_data(self, image_path: str) -> InvoiceData:
        with open(image_path, "rb") as f:
            image_bytes = f.read()

        prompt = f"""
        Actúa como experto contable de Ecuador. 
        Analiza esta factura de rosas y extrae los datos.
        Es obligatorio seguir este esquema JSON: {InvoiceData.model_json_schema()}
        """

        response = self.client.models.generate_content(
            model=self.model_id,
            contents=[
                prompt,
                types.Part.from_bytes(data=image_bytes, mime_type='image/png')
            ],
            config=types.GenerateContentConfig(response_mime_type='application/json')
        )

        return InvoiceData(**json.loads(response.text))
