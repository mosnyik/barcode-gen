from PIL import Image
import barcode
from barcode.writer import ImageWriter
import io

def add_barcode_to_image(input_image_path, barcode_data, output_image_path):
    # Generate barcode as an image
    CODE128 = barcode.get_barcode_class('code128')
    barcode_img = CODE128(barcode_data, writer=ImageWriter())
    barcode_bytes = io.BytesIO()
    barcode_img.write(barcode_bytes)
    barcode_bytes.seek(0)

    # Open the original image and barcode image
    base_img = Image.open(input_image_path).convert("RGBA")
    barcode_overlay = Image.open(barcode_bytes).convert("RGBA")

    # Resize barcode if needed
    barcode_overlay = barcode_overlay.resize((150, 70))  # width x height

    # Position barcode at bottom-right corner
    x = base_img.width - barcode_overlay.width - 10
    y = base_img.height - barcode_overlay.height + 5

    # Paste barcode onto image
    base_img.paste(barcode_overlay, (x, y), barcode_overlay)

    # Save result
    base_img.save(output_image_path)
    print(f"✅ Barcode added successfully: {output_image_path}")

# Example usage
add_barcode_to_image("./venv/notes/1k.png", "sirfitech123", "./venv/1k/output_1k.png")
