# ============================================================
# RÉSUMÉ DU SUJET : Lists (HackerRank)
# ============================================================
# On part d'une liste vide.
# Entrée :
#   - N : nombre de commandes
#   - N lignes, chacune étant une commande :
#       insert i e  -> insère l'entier e à la position i
#       print       -> affiche la liste
#       remove e    -> supprime la 1re occurrence de e
#       append e    -> ajoute e à la fin
#       sort        -> trie la liste
#       pop         -> retire le dernier élément
#       reverse     -> inverse la liste
#
# BUT : exécuter les commandes dans l'ordre. Seule la commande
#       "print" produit un affichage (la liste sur une ligne).
#
# Note : la traduction a mélangé les mots (Imprimer, Supprimer,
# Annexe, tri, Pop, inverse). Dans la vraie entrée, les commandes
# sont en anglais : insert, print, remove, append, sort, pop, reverse.
#
# LOGIQUE :
# 1. Créer une liste vide.
# 2. Pour chaque ligne : découper en mots avec split().
#    - 1er mot = nom de la commande
#    - mots suivants = arguments (à convertir en int)
# 3. Appeler la méthode de liste correspondante.
# ============================================================

if __name__ == '__main__':
    N = int(input())
    lst = []

    for _ in range(N):
        command, *args = input().split()
        args = list(map(int, args))

        if command == "insert":
            lst.insert(args[0], args[1])
        elif command == "print":
            print(lst)
        elif command == "remove":
            lst.remove(args[0])
        elif command == "append":
            lst.append(args[0])
        elif command == "sort":
            lst.sort()
        elif command == "pop":
            lst.pop()
        elif command == "reverse":
            lst.reverse()