# ============================================================
# RÉSUMÉ DU SUJET : Runner-Up Score (score finaliste)
# ============================================================
# On a les scores de n participants de la Journée des sports.
#
# Entrée :
#   - 1re ligne : n, le nombre de scores
#   - 2e ligne  : n entiers séparés par des espaces
#
# BUT : afficher le DEUXIÈME PLUS GRAND score (le finaliste).
#
# Attention : les doublons comptent comme UN SEUL score.
#   Exemple : 2 3 6 6 5
#     - maximum          = 6
#     - deuxième maximum = 5   (et non 6, car 6 est déjà le max)
#   Réponse : 5
#
# Étapes de la solution :
#   1. Lire n (on ne s'en sert pas vraiment ensuite)
#   2. Lire la ligne de scores et la convertir en liste d'entiers
#   3. Retirer les doublons avec set() : [2, 3, 6, 6, 5] -> {2, 3, 5, 6}
#   4. Trouver le maximum, puis le retirer : On retire le maximum (6), il reste {2, 3, 5}
#   5. Le maximum restant est le score finaliste : return Le nouveau maximum (5) est le deuxième plus grand score
#
# Sortie : un seul entier.
# ============================================================


def score_finaliste(scores):
    score_set = set(scores)
    score_set.remove(max(score_set))
    return max(score_set) 

if __name__ == '__main__':
    n = int(input()) # tapée au clavier 2 3 6 6 5
    scores = list(map(int, input().split())) #'2 3 6 6 5'.split()   # ['2', '3', '6', '6', '5']
    print(score_finaliste(scores))
    print(score_finaliste([2, 3, 6, 6, 5]))