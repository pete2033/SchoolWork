import qrcode

data="https://outlook.cloud.microsoft/mail/"

qr_img=qrcode.make(data)

qr_img.save("myQRcode.png")



from faker import Faker
fake=Faker("tr_TR")
print("sample data:",fake.name())
print(fake.name())
print(fake.address())

import pyshorteners
myurl=pyshorteners.Shortener()
print(myurl.tinyurl.short("https://www.marvel.com/"))


