nums = list(map(int, input("Enter numbers: ").split()))
even = [n for n in nums if n % 2 == 0]
odd = [n for n in nums if n % 2 != 0]
print("Even:", even)
print("Odd:", odd)
