# NOTE: B4 --------------------------------------------------------------------
print(" B4 (test) ------------------------------------------- ")

# TODO: test care verifica faptul cheie: ce e in acum si nu in baza iese corect
def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}