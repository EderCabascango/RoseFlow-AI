from PIL import Image, ImageDraw, ImageFont

def create_synthetic_invoice(output_path="factura_prueba.png"):
    # 1. Crear un lienzo blanco (Fondo de la factura)
    width, height = 800, 1000
    image = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)

    # 2. Contenido de la factura (Texto sintético)
    text_content = [
        "FACTURA DE EXPORTACIÓN - ROSAS DE CAYAMBE",
        "------------------------------------------",
        "Proveedor: Finca Las Rosas S.A.",
        "RUC: 1790001234001",
        "Fecha: 2026-04-16",
        "",
        "Detalle del Pedido:",
        "Variedad: Freedom",
        "Cantidad: 1500 tallos",
        "Precio Unitario: $0.42",
        "",
        "Subtotal: $630.00",
        "IVA (15%): $94.50",
        "TOTAL A PAGAR: $724.50",
        "------------------------------------------",
        "Gracias por su compra."
    ]

    # 3. Dibujar el texto en la imagen
    y_position = 50
    for line in text_content:
        # Usamos una fuente por defecto para no complicarnos con archivos .ttf
        draw.text((50, y_position), line, fill=(0, 0, 0))
        y_position += 40

    # 4. Guardar la imagen
    image.save(output_path)
    print(f"✅ Factura sintética generada en: {output_path}")

if __name__ == "__main__":
    create_synthetic_invoice()