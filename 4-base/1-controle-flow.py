
# Conditional Statements

nombre = int(input('entre nombre :'))

if nombre < 0 :
    print('Nombre negatif')
elif nombre == 0 :
    print("Zero")
else :
    print("nombre positive")
    
    
# Operateur Ternaire

age = None

adult = True if age >= 18 else False

# Boucle (Loops)

# Loop through a list

fruits = ['apple', 'banane', 'cherry']

for fruit in fruits:
    print(fruit)

# Loop with range (Boucle a travers une plage)
for i in range(5):
    print(i)

# [0,1,2,3,4]

# While Loop . Ex : count down from 5
count = 5
while count > 0 :
    print(count)
    count -= 1
    
# Using Brek and continue for Control Flow
for i in range(10):
    if i == 5:
        break
    print(i)