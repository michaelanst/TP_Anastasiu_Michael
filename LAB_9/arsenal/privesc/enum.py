import argparse, json, os

# NOTE: Setam folderul "start" relativ la locul unde se afla acest fisier (enum.py)
cale_date = os.path.join(os.path.dirname(__file__), "start")

# NOTE: A1 --------------------------------------------------------------------
print(" A1 ------------------------------------------- ")
def citeste_linii(cale):
    with open(cale, encoding="utf-8") as f:
        # TODO: intoarce lista liniilor .strip(), fara cele goale si fara cele cu #
        return [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]

cai = citeste_linii(os.path.join(cale_date, "suid.txt"))
print("linii SUID:", len(cai))

# NOTE: A2 --------------------------------------------------------------------
print("\n A2 ------------------------------------------- ")
def nume(cale):
    # TODO: intoarce ce e dupa ultimul "/" (vezi rsplit)
    return cale.rsplit("/", 1)[-1]

nume_unice = {nume(c) for c in cai}  # set comprehension
print("SUID distincte:", len(nume_unice))

# NOTE: A3 --------------------------------------------------------------------
print("\n A3 ------------------------------------------- ")
GTFO = {"find", "vim.basic", "vim", "nmap", "cp", "bash",
        "less", "awk", "python3", "perl"}

def suid_constatari(cale):
    cai = citeste_linii(cale)
    # TODO: pentru fiecare cale UNICA, in ordine sortata, un dict:
    #  {"cale": c, "nume": nume(c),
    #   "risc": "mare" daca nume(c) in GTFO, altfel "normal"}
    return [
        {"cale": c, "nume": nume(c),
         "risc": "mare" if nume(c) in GTFO else "normal"}
        for c in sorted(set(cai))
    ]

suid = suid_constatari(os.path.join(cale_date, "suid.txt"))
mari = [c for c in suid if c["risc"] == "mare"]
print(len(suid), "SUID,", len(mari), "cu risc mare")
print(sorted(c["nume"] for c in mari))

# NOTE: A4 --------------------------------------------------------------------
def sudo_constatari(cale):
    out = []
    for ln in citeste_linii(cale):
        user, drept = ln.split(" : ", 1)  # despachetare in tuplu
        # TODO: adauga {"user": user.strip(), "drept": drept.strip(),
        # "risc": "mare" daca "NOPASSWD" in drept, altfel "normal"}
        out.append({
            "user": user.strip(),
            "drept": drept.strip(),
            "risc": "mare" if "NOPASSWD" in drept else "normal"
        })
    return out

def cron_constatari(cale):
    out = []
    for ln in citeste_linii(cale):
        # TODO: campuri = ln.split(); user = campuri[5];
        # comanda = " ".join(campuri[6:]); dict cu user si comanda
        campuri = ln.split()
        user = campuri[5]
        comanda = " ".join(campuri[6:])
        out.append({"user": user, "comanda": comanda})
    return out

def enumereaza(d):
    return {
        "suid": suid_constatari(os.path.join(d, "suid.txt")),
        "sudo": sudo_constatari(os.path.join(d, "sudo.txt")),
        "cron": cron_constatari(os.path.join(d, "crontab.txt")),
    }

# NOTE: A5 --------------------------------------------------------------------
print("\n A5 ------------------------------------------- ")
def main():
    p = argparse.ArgumentParser()
    p.add_argument("capturi", nargs="?", default=cale_date) # nargs="?" ca sa mearga si fara argument
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    raport = enumereaza(a.capturi)
    if a.json:
        print(json.dumps(raport, indent=2, ensure_ascii=False))
        return
    for categorie, lista in raport.items():
        mari = [c for c in lista if c.get("risc") == "mare"]
        print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")
    # TODO: utilizatorii implicati = multimea userilor din sudo REUNITA cu cei din cron
    utilizatori = ({c["user"] for c in raport["sudo"]}
                   | {c["user"] for c in raport["cron"]})
    print("utilizatori implicati:", ", ".join(sorted(utilizatori)))
    
    # Salvam fisierul json langa enum.py
    cale_json = os.path.join(os.path.dirname(__file__), "enum.json")
    with open(cale_json, "w", encoding="utf-8") as f:
        json.dump(raport, f, indent=2, ensure_ascii=False)
    print("Raport salvat in enum.json")

if __name__ == "__main__":
    main()