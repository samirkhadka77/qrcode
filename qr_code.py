import qrcode as qr

img = qr.make("https://www.linkedin.com/in/samirkhadka77/")
img.save("linkedin.png")