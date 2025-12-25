import qrcode

img = qrcode.make("hello world from pybeginner!")
img.save("hello_world_qr.png")
img.show()