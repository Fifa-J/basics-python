# ============================================================
# SUJET : List Comprehensions
# ============================================================
# On a un cuboïde (une boîte en 3D) de dimensions x, y, z,
# et un entier n.
#
# Chaque point de la grille 3D a des coordonnées [i, j, k] :
#   - i va de 0 à x (inclus)
#   - j va de 0 à y (inclus)
#   - k va de 0 à z (inclus)
#
# BUT : afficher la liste de tous les points [i, j, k]
#       dont la somme i + j + k est DIFFÉRENTE de n.
#
# Contraintes :
#   - Utiliser une compréhension de liste (pas de boucles
#     imbriquées classiques).
#   - Ordre lexicographique croissant (déjà garanti par
#     l'ordre des for : i, puis j, puis k).
#
# Entrée : 4 entiers (x, y, z, n), un par ligne.
# Sortie : une liste de listes.
#
# Exemple : x = y = z = 1, n = 2
#   Tous les points : [0,0,0] [0,0,1] [0,1,0] [0,1,1]
#                     [1,0,0] [1,0,1] [1,1,0] [1,1,1]
#   On retire ceux de somme 2 : [0,1,1] [1,0,1] [1,1,0]
#   Résultat : [[0,0,0], [0,0,1], [0,1,0], [1,0,0], [1,1,1]]
#
# Note : Exemple avec les lettres A, B, C
# Les permutations de A, B, C sont :
# ABC, ACB, BAC, BCA, CAB, CBA
# ============================================================

if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())

    # [ce qu'on garde] + 3 boucles (i, j, k) + filtre (somme != n)
    print([
        [i, j, k]
        for i in range(x + 1)
        for j in range(y + 1)
        for k in range(z + 1)
        if i + j + k != n
    ])
    
# x + 1 = la fin (exclue) 
# exemple list(range(3))   # [0, 1, 2]   → 3 n'est pas inclus.
# Le + 1 sert à inclure x.