def second_lowest_names(students):
    # 1. Récupérer toutes les notes
    notes = [score for name, score in students]

    # 2. Supprimer les doublons, puis trier
    notes_uniques = sorted(set(notes))

    # 3. La 2e plus basse note est à l'index 1
    second_lowest = notes_uniques[1]

    # 4. Garder les noms qui ont cette note
    names = [name for name, score in students if score == second_lowest]

    # 5. Trier alphabétiquement
    return sorted(names)


print(second_lowest_names([['Zoe', 5], ['Adam', 5], ['Lea', 8], ['Max', 8]]))
# ['Lea', 'Max']