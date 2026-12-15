
# Syntaxe: [expression for element in iterable]

carres = []
for i in range(5):
    carres.append(i ** 2)
    
# [0, 1, 4, 9, 16]

# comprehension
squart = [i ** 2 for i in range[5]]

# with conditon filter 
# Syntaxe: [expression for element in iterable if condition]

# with loop
numbers = [1, 2, 3, 4, 5, 6]
pairs = []
for n in numbers:
    if n % 2 == 0:
        pairs.append(n)
        
# comprehension
pairs = [n for n in numbers if n % 2 == 0]
# [2, 4, 6]
    
# for n in nombres correspond au deuxième n
# pairs.append(n) correspond au premier n


# Avec un if / else (transformation)
# Attention : quand il y a un else, le if se place avant le for , 
# syntaxe: [valeur_si_vrai if condition else valeur_si_faux for element in iterable]

temperatures = [-5, 3, -1, 8]
etiquettes = ["positif" if t > 0 else "négatif" for t in temperatures]
# ['négatif', 'positif', 'négatif', 'positif']


# Dictionnaires

{n : n ** 2 for n in range(4)}  # {0: 0, 1: 1, 2: 4, 3: 9}

# autre idée existe 

{n % 3 for n in range(10)}  # {0, 1, 2}