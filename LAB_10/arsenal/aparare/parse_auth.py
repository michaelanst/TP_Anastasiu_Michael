import re
import os
from collections import Counter

cale_date = os.path.join(os.path.dirname(__file__), "start", "auth.log")

TIPAR = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\S+) port")

# NOTE: A1 --------------------------------------------------------------------
def esec(linie):
    m = TIPAR.search(linie)
    # TODO: daca m e None, intoarce None;
    #  altfel intoarce (m.group(1), m.group(2))
    if m is None:
        return None
    return (m.group(1), m.group(2))

# NOTE: A2 --------------------------------------------------------------------
def citeste_esecuri(cale):
    esecuri = []
    try:
        f = open(cale, encoding="utf-8")
    except FileNotFoundError:
        print("nu gasesc", cale)
        return esecuri
    with f:
        for linie in f:
            r = esec(linie)
            # TODO: daca r nu e None, adauga {"user": r[0], "ip": r[1]}
            if r is not None:
                esecuri.append({"user": r[0], "ip": r[1]})
    return esecuri

# NOTE: A3 --------------------------------------------------------------------
def pe_ip(esecuri):
    # TODO: intoarce un Counter al adreselor din esecuri
    #  (Counter(e["ip"] for e in esecuri))
    return Counter(e["ip"] for e in esecuri)

# NOTE: A4 --------------------------------------------------------------------
print("\n A4 ------------------------------------------- ")
def main():
    # Aici punem testele de proba din fisa
    import sys
    if len(sys.argv) > 1:
        cale = sys.argv[1]
    else:
        cale = cale_date

    esecuri = citeste_esecuri(cale)
    print("Esecuri de autentificare:", len(esecuri))
    counts = pe_ip(esecuri)
    for ip, n in counts.most_common():
        print(f" {ip}: {n}")

if __name__ == "__main__":
    main()