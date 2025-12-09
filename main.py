list comprehension

1 - misol

words = ["car", "bike", "bus"]
result = [w[::-1] for w in words]
print(result)

2 - misol

numbers = [1, 2, 3, 4]
result = [x * 2 for x in numbers]
print(result)

3 - misol

numbers = [65, 85, 45, 95, 70]
result = [x for x in numbers if x > 70]
print(result)

4 - misol

words = ["hello", "123", "world", "456"]
result = ["".join([c for c in w if c.isalpha()]) for w in words]
print(result)

5 - misol
result = [x for x in range(1, 21) if x % 3 == 1]
print(result)

6 - misol

numbers = [1, 2, 3, 4, 5]
result = ["even" if x % 2 == 0 else "odd" for x in numbers]
print(result)
