"""============================================================
RÉSUMÉ DU SUJET : Compress the String
============================================================
Entrée : une chaîne S composée de chiffres.

BUT : remplacer chaque groupe de caractères identiques
      CONSÉCUTIFS par le couple (X, c), où :
  - c = le caractère répété
  - X = le nombre de fois qu'il se répète d'affilée

Attention : le format est (nombre_de_répétitions, caractère),
avec c converti en entier.

Exemple : "1222311"
  - '1' une fois   -> (1, 1)
  - '2' trois fois -> (3, 2)
  - '3' une fois   -> (1, 3)
  - '1' deux fois  -> (2, 1)
  Sortie : (1, 1) (3, 2) (1, 3) (2, 1)

LOGIQUE :
1. groupby(s) regroupe les caractères consécutifs identiques
   et renvoie des paires (caractère, groupe).
2. Pour chaque groupe : compter ses éléments avec len(list(g)).
3. Construire le couple (compte, int(caractère)).
4. Afficher tous les couples séparés par un espace.
============================================================
"""

from itertools import groupby

# if __name__ == '__main__':
#     s = input()
#     result = [(len(list(group)), int(key)) for key, group in groupby(s)]
#     print(*result)

character = input()
result = []
for key, group in groupby(character):
    count = len(list(group))
    result.append((count), int(key))
print(*result)
    
    
# print(*result) déballe la liste : chaque tuple est affiché, séparé par un espace, comme l'exige l'énoncé.