numbers = []
while len(numbers) < 10:
    numbers.append(int(input(f"Task 6 - Enter integer {len(numbers) + 1}/10: ")))
even = [n for n in numbers if n % 2 == 0]
odd = [n for n in numbers if n % 2 != 0]
print("Even:", even)
print("Odd:", odd)
