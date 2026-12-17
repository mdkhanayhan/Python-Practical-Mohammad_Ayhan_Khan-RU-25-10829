# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=1):
    """Read an integer using explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    return n > 1 and prime_factors(n) == [n]


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))


MENU = """
===== Number Theory & Pattern Suite =====
1. Prime factors & prime check
2. Armstrong & Palindrome verification
3. GCD / LCM
4. Numeric pyramid pattern
5. (Reserved for future option)
0. Exit
"""

while True:
    print(MENU)
    choice = input("Enter your choice: ").strip()

    if choice not in ("1", "2", "3", "4", "5", "0"):
        print("Invalid choice! Please try again.")
        continue  # re-prompt on invalid choice

    if choice == "0":
        print("Goodbye!")
        break  # exit the program

    if choice == "1":
        n = read_int("Enter a number (>= 1): ")
        factors = prime_factors(n)
        print(f"Prime factors of {n}: {factors if factors else 'none'}")
        print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")
    elif choice == "2":
        n = read_int("Enter a number (>= 0): ", minimum=0)
        print(f"{n} is {'an' if is_armstrong(n) else 'not an'} Armstrong number.")
        print(f"{n} is {'a' if is_palindrome(n) else 'not a'} palindrome.")
    elif choice == "3":
        a = read_int("Enter first number: ")
        b = read_int("Enter second number: ")
        g = gcd(a, b)
        print(f"GCD({a}, {b}) = {g}")
        print(f"LCM({a}, {b}) = {a * b // g}")
    elif choice == "4":
        rows = read_int("Enter number of rows: ")
        pyramid(rows)
    elif choice == "5":
        print("Option 5 is reserved for a future feature.")
        pass  # placeholder for a future option
