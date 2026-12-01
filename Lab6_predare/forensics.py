# NOTE: B1 --------------------------------------------------------------------
print(" B1 ------------------------------------------- ")

def tip_real(cale):
    cap = open(cale, "rb").read(8)
    # TODO: daca cap incepe cu b"%PDF" -> "pdf"
    #       b"\x89PNG" -> "png" ; b"\xff\xd8" -> "jpeg"
    #       b"PK\x03\x04" -> "zip/docx"
    if cap.startswith(b"%PDF"):
        return "pdf"
    if cap.startswith(b"\x89PNG"):
        return "png"
    if cap.startswith(b"\xff\xd8"):
        return "jpeg"
    if cap.startswith(b"PK\x03\x04"):
        return "zip/docx"
    return cap.hex()

print(tip_real("probe/foto.jpg"))

# NOTE: B2 --------------------------------------------------------------------
print("\n B2 ------------------------------------------- ")

import re
date = open("probe/ascuns.png", "rb").read()
# TODO: for m in re.findall(rb"[ -~]{4,}", date): print(m.decode())
# cauta un indiciu: o cale, un mesaj, un nume de fisier
for m in re.findall(rb"[ -~]{4,}", date):
    print(m.decode())

# NOTE: B3 --------------------------------------------------------------------
print("\n B3 ------------------------------------------- ")

from PIL import Image
from PIL.ExifTags import TAGS
exif = Image.open("probe/foto.jpg")._getexif() or {}
for id, val in exif.items():
    print(TAGS.get(id, id), "=", val)

# TODO: ia blocul GPS (tag 34853) si tipareste
#       latitudinea si longitudinea
gps = exif.get(34853)
if gps:
    print("GPS brut:", gps)
    def grade_zecimale(coord, ref):
        d, m, s = coord
        d, m, s = float(d), float(m), float(s)
        val = d + m / 60 + s / 3600
        if ref in ("S", "W"):
            val = -val
        return val
    lat = grade_zecimale(gps[2], gps[1])
    lon = grade_zecimale(gps[4], gps[3])
    print("Latitudine:", lat)
    print("Longitudine:", lon)

# NOTE: B4 --------------------------------------------------------------------
print("\n B4 ------------------------------------------- ")

date = open("probe/ascuns.png", "rb").read()
i = date.find(b"PK\x03\x04")
# TODO: daca i != -1:
#   open("gasit.zip","wb").write(date[i:])
#   print("arhiva extrasa de la octetul", i)
# apoi dezarhiveaza si vezi ce era inauntru
if i != -1:
    open("gasit.zip", "wb").write(date[i:])
    print("arhiva extrasa de la octetul", i)    

# NOTE: B5 --------------------------------------------------------------------
print(" B5 ------------------------------------------- ")

from PIL import Image
img = Image.open("probe/foto.jpg").convert("RGB")
px = list(img.getdata())
mesaj = b"FLAG{ascuns_in_pixeli}"
biti = "".join(f"{x:08b}" for x in mesaj)

# TODO: pentru fiecare bit, ia un canal si pune
#   canal = (canal & ~1) | int(bit)
px_nou = []
idx = 0
for (r, g, b) in px:
    canale = [r, g, b]
    for c in range(3):
        if idx < len(biti):
            canale[c] = (canale[c] & ~1) | int(biti[idx])
            idx += 1
    px_nou.append(tuple(canale))

# TODO: img.putdata(px_nou); img.save("stego.png")
img.putdata(px_nou)
img.save("stego.png")
print("mesaj ascuns in stego.png")

# NOTE: B6 --------------------------------------------------------------------
print("\n B6 ------------------------------------------- ")

px = list(Image.open("stego.png").convert("RGB").getdata())
biti = ""
for (r, g, b) in px:
    # TODO: aduna ultimii biti (r&1, g&1, b&1)
    biti += str(r & 1) + str(g & 1) + str(b & 1)

# TODO: grupeaza cate 8 biti -> octeti -> text
#       opreste-te la primul octet 0 (final de mesaj)
octeti = bytearray()
for i in range(0, len(biti) - 7, 8):
    octet = int(biti[i:i+8], 2)
    if octet == 0:
        break
    octeti.append(octet)

print("mesaj dezvaluit:", octeti.decode("latin1"))

