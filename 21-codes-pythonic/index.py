# best practices:
#     . use descriptive variable names
#     . write modular code with funtions and classe
#     . Follow PEP 8 style guidelines
#     . Avoid redundancy. leverage python's powerful builts-ins


# Liste Comprehension
# [expression for item in iterable if condition]
# Exemple: create a list of squares
squares = [x**2 for x in range(10)]
print (squares)

#Filter
evens = [x for x in range(10) if x % 2 == 0]

# Lambda Functions ( the equivalent using an arrow function in JavaScript)
# Anonymous, single-expression functions defined using the lambda keyword

# lambda agruments: expression

add = lambda x, y: x + y
print(add(3, 5))

# map(), filter(), dans reduce()

# map() : applies a function to each item in an iterable

numbers = [1,2,3,4,5]

squares_map = map(lambda x: x**2, numbers)
print(list(squares_map))

# javascript
# const squaresMap = numbers.map(x => x ** 2);
# console.log(squaresMap);

# filter() : filters items based on condition

pairs = filter(lambda x: x % 2 == 0, numbers)
print(list(pairs))

# javascript
# const pairs = nombres.filter(x => x % 2 === 0);

# Reduce() : reduces an iterables to single value
from functools import reduce
somme = reduce(lambda acc, x: acc + x, numbers, 0)   # 15
print(somme)

# javascript
# const somme = nombres.reduce((acc, x) => acc + x, 0); // 15

