# ============================================================
# RÉSUMÉ DU SUJET : Mutations 
# ============================================================
# Une chaîne (str) est IMMUABLE : string[5] = 'k' provoque
# une TypeError.
#
# Entrée :
#   - 1re ligne : la chaîne s
#   - 2e ligne  : un entier (position) et un caractère,
#                 séparés par un espace
#
# BUT : remplacer le caractère à l'index "position" par
#       le caractère donné, puis afficher la nouvelle chaîne.
#
# Exemple : "abracadabra", position 5, caractère 'k'
#           -> "abrackdabra"
#
# LOGIQUE (2 approches) :
# 1. Convertir en liste, modifier l[position], recoller
#    avec "".join(l).
# 2. Découper : s[:position] + c + s[position+1:]
#    (tout avant + nouveau caractère + tout après)
# ============================================================

def mutate_string(string, position, character):
    to_list = list(string)
    to_list[position] = character
    return "".join(to_list)
    # return string[:position] + character + string[position + 1:]


if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)