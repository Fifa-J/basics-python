# ============================================================
# RÉSUMÉ DU SUJET : Finding the percentage
# ============================================================
# Entrée :
#   - n : nombre d'étudiants
#   - n lignes : "nom note1 note2 note3"
#   - dernière ligne : query_name (l'étudiant à interroger)
#
# Le stub construit un dictionnaire :
#   {'Krishna': [67.0, 68.0, 69.0], 'Arjun': [...], 'Malika': [...]}
#
# BUT : afficher la MOYENNE des notes de query_name,
#       avec exactement 2 chiffres après la virgule.
#
# Exemple : Malika -> [52, 56, 60] -> (52+56+60)/3 = 56.00
#
# Étapes à écrire :
#   1. Récupérer la liste de notes : student_marks[query_name]
#   2. Calculer : sum(notes) / len(notes)
#   3. Afficher avec le format "%.2f" (ou f"{x:.2f}")
# ============================================================

if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()

    # --- Ce que TU ajoutes ---
    notes = student_marks[query_name]
    moyenne = sum(notes) / len(notes)
    print(f"{moyenne:.2f}")