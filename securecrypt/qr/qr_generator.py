import qrcode

def generate_qr(data):

    img = qrcode.make(data)

    img.save("static/uploads/encrypted_qr.png")

    return "static/uploads/encrypted_qr.png"