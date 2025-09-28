a = int(input("Enter your number"))
b = int(input("Enter your number"))
c = int(input("Enter your number"))

print(f"Before swapping: a={a}, b={b}, c={c}")

a, b, c = b, c, a

print(f"After swapping: a={a}, b={b}, c={c}")