import qrcode
import os

def generate_qr(data, filename):
    os.makedirs("output", exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    filepath = f"output/{filename}.png"
    img.save(filepath)
    print(f"✅ QR code saved to {filepath}")

# --- Try it out ---
generate_qr("https://github.com/desilvapevin-create", "my-github")
generate_qr("https://www.google.com", "google")