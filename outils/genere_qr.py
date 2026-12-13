"""Génère le QR code PNG d'une page interactive.
Usage : python genere_qr.py URL fichier.png"""
import sys
import qrcode

url, sortie = sys.argv[1], sys.argv[2]
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
qr.add_data(url)
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save(sortie)
print("QR code enregistré :", sortie)
