import argparse
import json
import os
from collections import Counter

from arsenal.aparare.parse_auth import citeste_esecuri

# NOTE: B1 --------------------------------------------------------------------
def suspecti(counts, prag=10):
    if prag < 1:
        raise ValueError(f"prag invalid: {prag} (cel putin 1)")
    # TODO: intoarce lista de (ip, n) cu n >= prag,
    #  sortata descrescator dupa n
    return sorted([(ip, n) for ip, n in counts.items() if n >= prag], key=lambda x: x[1], reverse=True)

# NOTE: B3 --------------------------------------------------------------------
def main():
    p = argparse.ArgumentParser()
    p.add_argument("log", nargs="?", default=os.path.join(os.path.dirname(__file__), "start", "auth.log"))
    p.add_argument("--prag", type=int, default=10)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    esecuri = citeste_esecuri(a.log)
    counts = Counter(e["ip"] for e in esecuri)
    sus = suspecti(counts, a.prag)

    # TODO: cu --json, scoate json.dumps cu {esecuri, pe_ip, suspecti};
    # fara, un rezumat cu "BRUTE FORCE" pe fiecare suspect
    if a.json:
        raport = {
            "esecuri": esecuri,
            "pe_ip": dict(counts),
            "suspecti": sus
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    print("Esecuri de autentificare:", len(esecuri))
    for ip, n in counts.most_common():
        print(f" {ip}: {n}")
    
    print(f"Suspecti (prag {a.prag}):")
    for ip, n in sus:
        print(f" {ip} ({n} incercari)")
        print(" BRUTE FORCE")

if __name__ == "__main__":
    main()