# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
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
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def option_a():
    n = read_int("Enter a number (>=2): ", 2)
    print(f"Prime factors of {n}: {prime_factors(n)}")
    print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")


def option_b():
    n = read_int("Enter a number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"{n} is {'an' if total == n else 'not an'} Armstrong number.")
    print(f"{n} is {'a' if digits == digits[::-1] else 'not a'} Palindrome.")


def option_c():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    x, y = a, b
    while y:                          # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


def option_d():
    rows = read_int("Enter number of rows: ")
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def option_e():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("a) Prime factors & prime check")
        print("b) Armstrong & Palindrome check")
        print("c) GCD / LCM")
        print("d) Numeric pyramid")
        print("e) (Future option - placeholder)")
        print("x) Exit")
        choice = input("Choose an option: ").strip().lower()

        if choice == "a":
            option_a()
        elif choice == "b":
            option_b()
        elif choice == "c":
            option_c()
        elif choice == "d":
            option_d()
        elif choice == "e":
            option_e()
            print("This option is not implemented yet.")
        elif choice == "x":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
            continue                  # re-prompt


if __name__ == "__main__":
    main()