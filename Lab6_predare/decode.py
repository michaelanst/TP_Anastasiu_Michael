# NOTE: A1 --------------------------------------------------------------------
print(" A1 ------------------------------------------- ")
s = "Salut"
b = s.encode()                                    # bytes
print(b, b[0])                                    # b"Salut" 83

 # TODO: tipareste b.hex() si refa bytes din hex cu bytes.fromhex(...)

hex = b.hex()                                    
print("mesajul in hex:", hex)

b2 = bytes.fromhex(hex)
print("mesajul refacut:", b2)

# NOTE: A2 --------------------------------------------------------------------
print("\n A2 ------------------------------------------- ")


import re
def ghici_strat(s):
    # TODO: daca are %xx -> "url"
    if re.search(r"%[0-9a-fA-F]{2}", s):
        return "url"
    # TODO: daca doar 0-9 a-f si lungime para -> "hex"
    if re.match(r"^[0-9a-fA-F]+$", s) and len(s) % 2 == 0:
        return "hex"
    # TODO: daca doar A-Za-z0-9+/= -> "base64"
    if re.match(r"^[A-Za-z0-9+/=]+$", s):
        return "base64"
    return "necunoscut"

print(ghici_strat("%2Fetc"))   # url
print(ghici_strat("48656c6c6f"))  # hex

# NOTE: A3 --------------------------------------------------------------------

from urllib.parse import unquote
import base64
def desfa(s):
    strat = ghici_strat(s)

    # TODO: pentru fiecare strat, decodeaza
    #   base64 -> base64.b64decode(s)
    #   hex    -> bytes.fromhex(s)
    #   url    -> unquote(s).encode()
    # intoarce (strat, rezultat_bytes)
    if strat == "base64":
            return strat, base64.b64decode(s)

    if strat == "hex":
        return strat, bytes.fromhex(s)

    if strat == "url":
        return strat, unquote(s).encode()

    return strat, s.encode()


# NOTE: A4 --------------------------------------------------------------------
print("\n A4 ------------------------------------------- ")


def citibil(b):
    # TODO: True daca toti octetii sunt 32..126
    return all(32 <= c < 127 for c in b)
 
val = "NTM1OTU3NTk="
for _ in range(8):
    strat, b = desfa(val)
    # TODO: daca citibil(b): opreste si tipareste
    #       altfel val = b.decode(); continua
    if citibil(b):
        print("strat:", strat)
        print("rezultat:", b.decode())
        break

    val = b.decode()

# NOTE: A5 --------------------------------------------------------------------
print("\n A5 ------------------------------------------- ")


date = open("probe/xor.bin", "rb").read()
for k in range(256):
    clar = bytes(b ^ k for b in date)
    # TODO: daca citibil(clar):
    #       print("cheie:", k, clar.decode())
    if citibil(clar):
        print("cheie:", k, clar.decode())

# NOTE: A6 --------------------------------------------------------------------
print("\n A6 ------------------------------------------- ")

import hashlib

tinta = open("probe/hashuri.txt").readline().strip()
print(len(tinta))   # 32 md5 / 40 sha1 / 64 sha256

for cuv in open("probe/wordlist.txt", encoding="latin1"):
    cuv = cuv.strip()
    # TODO: daca hashlib.md5(cuv.encode()).hexdigest() == tinta: print("gasit:", cuv); break
    if len(tinta) == 32:
        if hashlib.md5(cuv.encode()).hexdigest() == tinta:
            print("gasit:", cuv); break
    elif len(tinta) == 40:
        if hashlib.sha1(cuv.encode()).hexdigest() == tinta:
            print("gasit:", cuv); break
    elif len(tinta) == 64:
        if hashlib.sha256(cuv.encode()).hexdigest() == tinta:
            print("gasit:", cuv); break

# NOTE: A7 --------------------------------------------------------------------

if __name__ == "__main__":
    print("\n A7 ------------------------------------------- ")

    import argparse, json

    p = argparse.ArgumentParser()
    p.add_argument("intrare")          # sir sau cale
    p.add_argument("--fisier", action="store_true")
    a = p.parse_args()

    # TODO: daca a.fisier, citeste octetii din cale;
    #       altfel trateaza intrarea ca sir
    if a.fisier:
        date = open(a.intrare, "rb").read()
        strat, rezultat = "binar", date
    else:
        strat, rezultat = desfa(a.intrare)

    # TODO: salveaza {strat, rezultat} in arsenal/forensics/fisa.json
    with open("arsenal/forensics/fisa.json", "w", encoding="utf-8") as f:
        json.dump(
            {"strat": strat, "rezultat": rezultat.decode("latin1")},
            f, ensure_ascii=False, indent=2
        )
    print("fisa salvata:", strat)

