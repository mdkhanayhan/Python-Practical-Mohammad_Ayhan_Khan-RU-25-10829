# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics


def read_number(prompt, cast, lo, hi):
    while True:
        try:
            value = cast(input(prompt))
        except ValueError:
            print("  Invalid input, try again.")
            continue
        if value < lo or value > hi:
            print(f"  Value must be between {lo} and {hi}.")
            continue
        return value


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


n = read_number("Number of students: ", int, 1, 100)

# Nested tuple of tuples: (roll_no, name, (m1, m2, m3, m4))
students = ()
for i in range(1, n + 1):
    print(f"\n--- Student {i} ---")
    roll = read_number("Roll no: ", int, 1, 10**9)
    name = input("Name: ").strip()
    marks = tuple(read_number(f"Marks in subject {s} (0-100): ", float, 0, 100) for s in range(1, 5))
    students += ((roll, name, marks),)

results = []  # (roll, name, total, percentage, grade, passed_all)
for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results.append((roll, name, total, pct, letter_grade(pct), passed_all))

print("\n" + "=" * 76)
print(f"{'Roll':<8}{'Name':<16}{'M1':>6}{'M2':>6}{'M3':>6}{'M4':>6}{'Total':>8}{'%':>8}{'Grade':>7}")
print("=" * 76)
for (roll, name, (m1, m2, m3, m4)), (_, _, total, pct, grade, _) in zip(students, results):
    print(f"{roll:<8}{name:<16}{m1:>6.1f}{m2:>6.1f}{m3:>6.1f}{m4:>6.1f}{total:>8.1f}{pct:>8.2f}{grade:>7}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer: {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for idx in range(4):
    avg = sum(s[2][idx] for s in students) / n
    print(f"  Subject {idx + 1}: {avg:.2f}")

print(f"\nStudents passing all subjects (>= 40 each): {sum(1 for r in results if r[5])}")

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("\nRanked tuple of names:", ranked)
for rank, name in enumerate(ranked, start=1):
    print(f"  {rank}. {name}")
