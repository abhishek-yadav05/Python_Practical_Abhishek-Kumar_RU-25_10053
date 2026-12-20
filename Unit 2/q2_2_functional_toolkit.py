# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0          # global scope: total operations executed


def track():
    global operations_count
    operations_count += 1


# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):   # default argument
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_message = f"{greeting}, {name}{punctuation}"   # local variable
    return local_message


def scope_demo():
    x = "local x"
    def inner():
        nonlocal x
        x = "modified by inner"
    inner()
    print("  Local value:", x)
    print("  Global operations_count:", operations_count)


# ---------- (c) Data pipeline ----------
def pipeline(data):
    no_negatives = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, no_negatives))
    discounted = list(map(lambda x: round(x * 0.9, 2), no_negatives))
    squared = list(map(lambda x: x ** 2, evens))
    print("  Cleaned (no negatives):", no_negatives)
    print("  Evens                 :", evens)
    print("  10% discounted        :", discounted)
    print("  Evens squared         :", squared)


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Enter a valid integer.")


def main():
    while True:
        print("\n1. Fibonacci  2. Factorial  3. List sum  4. Binary search")
        print("5. Arguments & scope demo  6. Data pipeline  7. Exit")
        c = input("Choice: ").strip()
        if c == "1":
            n = get_int("n: ")
            print("  Fibonacci series:", [fibonacci(i) for i in range(n)])
        elif c == "2":
            n = get_int("n: ")
            print(f"  {n}! =", factorial(n) if n >= 0 else "undefined for negatives")
        elif c == "3":
            nums = [int(x) for x in input("Numbers (space separated): ").split()]
            print("  Sum =", list_sum(nums))
        elif c == "4":
            nums = sorted(int(x) for x in input("Numbers (space separated): ").split())
            t = get_int("Target: ")
            idx = binary_search(nums, t)
            print(f"  Sorted list: {nums}")
            print("  Found at index" if idx != -1 else "  Not found", idx if idx != -1 else "")
        elif c == "5":
            print(" ", greet("Asha"))
            print(" ", greet("Ravi", "Welcome"))
            print(" ", greet(punctuation="?", name="Meena"))      # keyword args
            scope_demo()
        elif c == "6":
            data = [float(x) for x in input("Numbers (space separated): ").split()]
            pipeline(data)
        elif c == "7":
            print(f"Total recursive/function operations executed: {operations_count}")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
