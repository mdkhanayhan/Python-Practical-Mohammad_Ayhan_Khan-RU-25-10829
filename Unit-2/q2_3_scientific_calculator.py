# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


BINARY_OPS = {"add", "sub", "mul", "div", "pow"}
UNARY_OPS = {"sqrt", "log", "sin", "cos", "tan"}

history = []  # in-memory list of valid calculations


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b  # may raise ZeroDivisionError
    if op == "pow":
        return math.pow(a, b)  # may raise OverflowError / ValueError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":
        return math.log10(a)  # ValueError for a <= 0
    if op == "sin":
        return round(math.sin(math.radians(a)), 10)
    if op == "cos":
        return round(math.cos(math.radians(a)), 10)
    if op == "tan":
        return round(math.tan(math.radians(a)), 10)


print("Scientific Calculator")
print("Binary : add sub mul div pow")
print("Unary  : sqrt log(base 10) sin cos tan (angles in degrees)")
print("Type 'q' to quit.\n")

while True:
    op = input("Operation: ").strip().lower()
    if op == "q":
        break
    if op not in BINARY_OPS | UNARY_OPS:
        print("  Unknown operation.\n")
        continue
    try:
        a = float(input("  First number : "))
        b = float(input("  Second number: ")) if op in BINARY_OPS else None
        result = calculate(op, a, b)
    except ValueError as e:
        print(f"  [ValueError] Invalid input or math domain error: {e}")
    except ZeroDivisionError:
        print("  [ZeroDivisionError] Division by zero is not allowed.")
    except OverflowError:
        print("  [OverflowError] Result is too large to represent.")
    except NegativeSqrtError as e:
        print(f"  [NegativeSqrtError] {e}")
    else:
        history.append({"op": op, "a": a, "b": b, "result": result})
        print(f"  Result = {result}")
    finally:
        print(f"  [Audit] valid calculations logged so far: {len(history)}\n")

print("\n=== Calculation History ===")
if history:
    for i, h in enumerate(history, start=1):
        operands = f"{h['a']}" if h["b"] is None else f"{h['a']}, {h['b']}"
        print(f"{i}. {h['op']}({operands}) = {h['result']}")
else:
    print("No valid calculations.")
