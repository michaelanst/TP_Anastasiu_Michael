from dataclasses import dataclass, asdict
import json
import os

cale_start = os.path.join(os.path.dirname(__file__), "start")

# NOTE: A1 --------------------------------------------------------------------
print("-----------------A1-----------------------")
@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe")
print(p.pid, p.nume)
print(p)

# NOTE: A2 --------------------------------------------------------------------
print("\n-----------------A2-----------------------")
CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")

# Redefinim clasa Proces ca sa includa metoda (suprascrie definitia de la A1)
@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        # TODO: True daca una din CAI_SUSPECTE e in self.cale
        return any(c in self.cale for c in CAI_SUSPECTE)

p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe")
print(p.e_suspect())  # True (update.exe din Temp)

# NOTE: A3 --------------------------------------------------------------------
SUSPECTE_ID = {4625, 1102, 7045}

@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        # TODO: True daca self.id in SUSPECTE_ID SAU self.nivel == "critical"
        return self.id in SUSPECTE_ID or self.nivel == "critical"

# NOTE: A4 --------------------------------------------------------------------
print("\n-----------------A4-----------------------")
def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        # TODO: intoarce [Proces(**d) for d in json.load(f)]
        return [Proces(**d) for d in json.load(f)]

procese = procese_din_json(os.path.join(cale_start, "procese.json"))
print("procese:", len(procese))
print("suspecte:", sum(1 for p in procese if p.e_suspect()))

# NOTE: B1 --------------------------------------------------------------------
print("\n-----------------B1-----------------------")
@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            # TODO: return cls([Proces(**d) for d in json.load(f)])
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self):
        return len(self.procese)

inv = Inventar.din_json(os.path.join(cale_start, "procese.json"))
print("procese:", len(inv))

# NOTE: B2 --------------------------------------------------------------------
print("\n-----------------B2-----------------------")
# Adaugam metodele la clasa Inventar
@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self):
        return len(self.procese)

    def suspecte(self):
        # TODO: lista proceselor cu p.e_suspect()
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        # TODO: dict user -> lista de nume (foloseste setdefault)
        out = {}
        for p in self.procese:
            out.setdefault(p.user, []).append(p.nume)
        return out

inv = Inventar.din_json(os.path.join(cale_start, "procese.json"))
for p in inv.suspecte():
    print(f" [{p.pid}] {p.nume} {p.cale}")
print(inv.pe_user())

# NOTE: B3 --------------------------------------------------------------------
print("\n-----------------B3-----------------------")
def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        return [Eveniment(**d) for d in json.load(f)]

def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("capturi", nargs="?", default=cale_start)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    inv = Inventar.din_json(os.path.join(a.capturi, "procese.json"))
    ev = evenimente_din_json(os.path.join(a.capturi, "evenimente.json"))
    alarma = [e for e in ev if e.e_suspect()]

    # TODO: cu --json, json.dumps cu asdict pe suspecte si alarma;
    # fara, un rezumat citibil
    if a.json:
        raport = {
            "suspecte": [asdict(p) for p in inv.suspecte()],
            "alarma": [asdict(e) for e in alarma]
        }
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return

    print(f"Procese: {len(inv)} | suspecte: {len(inv.suspecte())}")
    for p in inv.suspecte():
        print(f"[{p.pid}] {p.nume} ({p.user}) {p.cale}")
    
    print(f"Evenimente: {len(ev)} | alarma: {len(alarma)}")
    for e in alarma:
        print(f"{e.id} [{e.nivel}] {e.cont}: {e.mesaj}")

if __name__ == "__main__":
    main()