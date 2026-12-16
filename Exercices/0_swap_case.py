# ============================================================
# RÉSUMÉ DU SUJET : sWAP cASE (HackerRank)
# ============================================================
# Entrée : une seule ligne contenant une chaîne s.
#
# BUT : inverser la casse de chaque lettre :
#   - minuscule -> MAJUSCULE
#   - MAJUSCULE -> minuscule
#   - tout ce qui n'est pas une lettre (chiffres, espaces,
#     ponctuation) reste inchangé.
#
# Exemple : "Www.HackerRank.com" -> "wWW.hACKERrANK.COM"
#
# LOGIQUE :
# 1. Python a une méthode native : s.swapcase().
# 2. Variante manuelle : parcourir chaque caractère, et
#    appliquer upper() si c'est une minuscule, lower() sinon.
# 3. La fonction renvoie la chaîne modifiée ; le programme
#    principal l'affiche.
# ============================================================

def swap_case(s):
    return s.swapcase()


if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result)