import os
from arsenal.privesc.enum import citeste_linii, nume, GTFO

cale_date = os.path.join(os.path.dirname(__file__), "start")

# NOTE: B1 --------------------------------------------------------------------
print(" B1 ------------------------------------------- ")
def cai(fisier):
    # TODO: intoarce MULTIMEA cailor din fisier (foloseste citeste_linii din enum)
    return set(citeste_linii(fisier))

baza = cai(os.path.join(cale_date, "baza_suid.txt"))
acum = cai(os.path.join(cale_date, "suid.txt"))
print("baza:", len(baza), " acum:", len(acum))

# NOTE: B2 --------------------------------------------------------------------
print("\n B2 ------------------------------------------- ")
# TODO: noi = acum - baza; print(len(noi), "SUID noi fata de sistemul curat");
# for c in sorted(noi): print(" ", c)
noi = acum - baza
print(len(noi), "SUID noi fata de sistemul curat")
for c in sorted(noi):
    print(" ", c)

# NOTE: B3 --------------------------------------------------------------------
print("\n B3 ------------------------------------------- ")
# TODO: risc = {nume(c): ("mare" if nume(c) in GTFO else "normal") for c in noi}
# TODO: periculoase = [c for c in sorted(noi) if nume(c) in GTFO]
# TODO: print("periculoase NOI:", periculoase)
risc = {nume(c): ("mare" if nume(c) in GTFO else "normal") for c in noi}
periculoase = [c for c in sorted(noi) if nume(c) in GTFO]
print("periculoase NOI:", periculoase)

# NOTE: B4 --------------------------------------------------------------------
def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}