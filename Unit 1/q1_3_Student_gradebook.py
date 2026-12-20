# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics

def letter_grade(pct):
    if pct >= 90:
        return "A"
    elif pct >= 75:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def read_marks(prompt):
    while True:
        try:
            m = float(input(prompt))
            if 0 <= m <= 100:
                return m
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Please enter a number.")


def main():
    while True:
        try:
            n = int(input("Number of students: "))
            if n > 0:
                break
        except ValueError:
            pass
        print("  Enter a positive integer.")

    students = ()                                   # nested tuple of tuples
    for i in range(n):
        print(f"\n--- Student {i + 1} ---")
        roll = input("Roll no: ").strip()
        name = input("Name: ").strip()
        marks = tuple(read_marks(f"Marks in subject {s + 1}: ") for s in range(4))
        students += ((roll, name, marks),)

    results = ()
    for roll_no, name, (m1, m2, m3, m4) in students:   # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results += ((roll_no, name, total, pct, letter_grade(pct), min(m1, m2, m3, m4)),)

    print("\n{:<8}{:<15}{:>8}{:>10}{:>8}".format("Roll", "Name", "Total", "Percent", "Grade"))
    print("-" * 49)
    for roll_no, name, total, pct, grade, _ in results:
        print(f"{roll_no:<8}{name:<15}{total:>8.1f}{pct:>9.2f}%{grade:>8}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass topper : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(4):
        avg = sum(st[2][s] for st in students) / n
        print(f"  Subject {s + 1}: {avg:.2f}")

    pass_mark = 40
    passed_all = sum(1 for r in results if r[5] >= pass_mark)
    print(f"\nStudents passing all subjects (>= {pass_mark}): {passed_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked by percentage:", ranked)
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")


if __name__ == "__main__":
    main()
