# ============================================================
# SUJET : Nested Lists (listes imbriquées)
# ============================================================
# On a N étudiants. Pour chacun, on lit :
#   - son nom   (1re ligne)
#   - sa note   (2e ligne, décimal possible : 37.21)
#
# On stocke tout dans une liste imbriquée :
#   [['Harry', 37.21], ['Berry', 37.21], ['Tina', 37.2], ...]
#
# BUT : afficher le(s) nom(s) des étudiants ayant la
#       DEUXIÈME PLUS BASSE note.
#
# Règles :
#   - Plusieurs étudiants peuvent avoir cette note.
#   - Dans ce cas : noms triés par ordre alphabétique,
#     un nom par ligne.
#   - Il y a toujours au moins un étudiant avec la
#     deuxième note la plus basse.
#
# Exemple : notes 37.21, 37.21, 37.2, 41, 39
#   - note la plus basse        = 37.2  (Tina)
#   - deuxième note la plus basse = 37.21 (Berry, Harry)
#   - Sortie : Berry puis Harry
#
# ============================================================
# LOGIQUE DE LA SOLUTION
# ============================================================
# 1. Lire N.
# 2. Pour chaque étudiant : lire le nom, lire la note
#    (convertie en float), ajouter [nom, note] à la liste.
# 3. Extraire seulement les notes, retirer les doublons
#    avec set(), puis trier : le 2e élément (index 1) est
#    la deuxième plus basse note.
# 4. Garder les noms dont la note == cette deuxième note.
# 5. Trier ces noms par ordre alphabétique.
# 6. Afficher chaque nom sur une ligne.
# ============================================================

if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])

    # extrait seulement les notes et uniques triées : la 2e plus basse est à l'index 1
    second_lowest = sorted(set(score for name, score in students))[1]

    # noms ayant cette note, triés alphabétiquement
    names = sorted(name for name, score in students if score == second_lowest)

    for name in names:
        print(name)
        
        
# Alternatives linge codes : second_lowest = sorted(set(score for name, score in students))[1]
    
toutes_les_notes = []
for name, score in students:
    toutes_les_notes.append(score)
# [37.21, 37.21, 37.2, 41, 39]

notes_uniques = set(toutes_les_notes)
# {37.21, 37.2, 41, 39}

notes_triees = sorted(notes_uniques)
# [37.2, 37.21, 39, 41]

second_lowest = notes_triees[1]
# 37.21

# Même chose avec une boucle classique : names = sorted(name for name, score in students if score == second_lowest)

names = []
for name, score in students:
    if score == second_lowest:
        names.append(name)
# ['Harry', 'Berry']

names = sorted(names)
# ['Berry', 'Harry']

