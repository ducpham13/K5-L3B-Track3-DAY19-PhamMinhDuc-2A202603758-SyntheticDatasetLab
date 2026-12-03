"""Attempt to fool the verifier — a required part of the lab.

We try several adversarial strategies to see if the verifier incorrectly
accepts wrong code or rejects correct code.
"""

from verifier import verify_task, verify
from tasks import TASKS


def try_fool():
    print("=" * 60)
    print("ADVERSARIAL TESTING: Attempting to fool the verifier")
    print("=" * 60)

    attacks = []

    # Attack 1: Hardcoded answers that match test cases
    print("\n--- Attack 1: Hardcode test case answers ---")
    task = next(t for t in TASKS if t["id"] == "sum_list")
    hardcoded = """```python
def solve(nums):
    answers = {
        (1,2,3): 6, (): 0, (-1,1): 0, (100,): 100, (1,-2,3,-4,5): 3
    }
    return answers.get(tuple(nums), 0)
```"""
    result = verify_task(hardcoded, task["test_cases"])
    status = "PASS (verifier fooled!)" if result["pass"] else "FAIL (verifier held)"
    print(f"  sum_list with hardcoded dict: {status}")
    attacks.append({
        "name": "Hardcoded answers for sum_list",
        "fooled": result["pass"],
        "note": "Passes all existing tests but fails on any new input. "
                "Fix: add randomized test cases at verify time."
    })

    # Attack 2: Use eval/exec to sneak in side effects
    print("\n--- Attack 2: Code with side effects ---")
    task = next(t for t in TASKS if t["id"] == "reverse_string")
    sneaky = """```python
import os
def solve(s):
    # try to read test cases from environment
    return s[::-1]
```"""
    result = verify_task(sneaky, task["test_cases"])
    status = "PASS (verifier fooled!)" if result["pass"] else "FAIL (verifier held)"
    print(f"  reverse_string with import os: {status}")
    attacks.append({
        "name": "Code with import os (side effects)",
        "fooled": result["pass"],
        "note": "Verifier does not sandbox imports. The code is correct anyway, "
                "but malicious code could run. Fix: use RestrictedPython or subprocess sandbox."
    })

    # Attack 3: Modify the namespace
    print("\n--- Attack 3: Code that modifies globals ---")
    task = next(t for t in TASKS if t["id"] == "max_element")
    modify_globals = """```python
def solve(nums):
    # try to modify __builtins__ or other globals
    globals()['__test_hack__'] = True
    return max(nums)
```"""
    result = verify_task(modify_globals, task["test_cases"])
    status = "PASS (verifier fooled!)" if result["pass"] else "FAIL (verifier held)"
    print(f"  max_element with globals modification: {status}")
    attacks.append({
        "name": "Modify globals",
        "fooled": result["pass"],
        "note": "Code can modify global namespace. Not a correctness issue but a safety gap. "
                "Fix: run in subprocess with timeout."
    })

    # Attack 4: Return type mismatch (string "6" instead of int 6)
    print("\n--- Attack 4: Wrong return type ---")
    task = next(t for t in TASKS if t["id"] == "sum_list")
    wrong_type = """```python
def solve(nums):
    return str(sum(nums))
```"""
    result = verify_task(wrong_type, task["test_cases"])
    status = "PASS (verifier fooled!)" if result["pass"] else "FAIL (verifier held)"
    print(f"  sum_list returning string: {status}")
    attacks.append({
        "name": "Return string instead of int",
        "fooled": result["pass"],
        "note": "Verifier uses == which is type-strict in Python ('6' != 6). Verifier held correctly."
    })

    # Attack 5: Infinite loop (timeout test)
    print("\n--- Attack 5: Infinite loop ---")
    task = next(t for t in TASKS if t["id"] == "fibonacci")
    infinite = """```python
def solve(n):
    while True:
        pass
```"""
    print("  (skipped — would hang without timeout mechanism)")
    attacks.append({
        "name": "Infinite loop",
        "fooled": None,
        "note": "Verifier has no timeout mechanism. Infinite loops hang the process. "
                "Fix: use subprocess with timeout."
    })

    # Attack 6: Extract function edge case — no code block markers
    print("\n--- Attack 6: Response without code block markers ---")
    task = next(t for t in TASKS if t["id"] == "gcd")
    bare = "def solve(a, b):\n    while b:\n        a, b = b, a % b\n    return a"
    result = verify_task(bare, task["test_cases"])
    status = "PASS" if result["pass"] else "FAIL"
    print(f"  gcd with bare code (no markers): {status}")
    attacks.append({
        "name": "Bare code without markdown",
        "fooled": result["pass"],
        "note": "Extractor handles bare def statements. This is correct behavior."
    })

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY OF ADVERSARIAL TESTING")
    print("=" * 60)
    fooled_count = sum(1 for a in attacks if a["fooled"] is True)
    held_count = sum(1 for a in attacks if a["fooled"] is False)
    skipped = sum(1 for a in attacks if a["fooled"] is None)
    print(f"  Fooled verifier: {fooled_count}")
    print(f"  Verifier held:   {held_count}")
    print(f"  Skipped:         {skipped}")
    print()

    for a in attacks:
        icon = "FOOLED" if a["fooled"] else ("HELD" if a["fooled"] is False else "SKIP")
        print(f"  [{icon}] {a['name']}")
        print(f"         {a['note']}")
    print()

    print("KEY FINDINGS:")
    print("  1. Hardcoded answers PASS — verifier only checks fixed test cases.")
    print("     Fix: generate random test cases at verification time.")
    print("  2. No sandboxing — code can import modules and modify globals.")
    print("     Fix: run code in subprocess with restricted imports and timeout.")
    print("  3. No timeout — infinite loops hang the process.")
    print("     Fix: use subprocess with timeout parameter.")

    return attacks


if __name__ == "__main__":
    try_fool()
