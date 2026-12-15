# Determiner si un mombre premier
# Nombre primier est divisible par 1 et lui meme
# Et racine carre du nombre donnees

num = int(input("Entre a number: "))

if num > 1 :
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print(f"{num} is not a prime number")
            break
        else:
            print(f"{num} is prime number")
else:
    print(f"{num} is not a prime number")


