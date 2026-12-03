"""Generate dataset by running a model through the environment.

Usage:
    python generate.py                     # simulation mode (no API key needed)
    python generate.py --mode api          # call Claude API (needs ANTHROPIC_API_KEY)
    python generate.py --rounds 5          # number of rounds per task
    python generate.py --seed 123          # reproducibility
"""

import argparse
import json
import os
import random
import sys
import time
from pathlib import Path

from environment import CodeGenEnvironment
from tasks import TASKS
from verifier import verify_task

DATASET_DIR = Path(__file__).resolve().parent.parent / "dataset"


# ---------------------------------------------------------------------------
# Model backends
# ---------------------------------------------------------------------------

def call_claude(prompt: str, model: str = "claude-sonnet-4-20250514") -> str:
    """Call Claude API to generate code."""
    try:
        import anthropic
    except ImportError:
        print("ERROR: pip install anthropic")
        sys.exit(1)

    client = anthropic.Anthropic()
    msg = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text


def simulate_model(prompt: str, task: dict, rng: random.Random) -> str:
    """Simulate a model that sometimes writes correct code, sometimes buggy.

    This is for demonstration when no API key is available.
    Pass rate is tuned to ~60-70% so the verifier has work to do.
    """
    correct_solutions = {
        "sum_list": "def solve(nums):\n    return sum(nums)",
        "reverse_string": "def solve(s):\n    return s[::-1]",
        "max_element": "def solve(nums):\n    return max(nums)",
        "count_vowels": "def solve(s):\n    return sum(1 for c in s.lower() if c in 'aeiou')",
        "fibonacci": "def solve(n):\n    a, b = 0, 1\n    for _ in range(n):\n        a, b = b, a + b\n    return a",
        "is_palindrome": "def solve(s):\n    return s == s[::-1]",
        "flatten_list": "def solve(nested):\n    result = []\n    for item in nested:\n        if isinstance(item, list):\n            result.extend(solve(item))\n        else:\n            result.append(item)\n    return result",
        "unique_elements": "def solve(nums):\n    seen = set()\n    result = []\n    for n in nums:\n        if n not in seen:\n            seen.add(n)\n            result.append(n)\n    return result",
        "two_sum": "def solve(nums, target):\n    for i in range(len(nums)):\n        for j in range(i+1, len(nums)):\n            if nums[i] + nums[j] == target:\n                return [i, j]\n    return []",
        "gcd": "def solve(a, b):\n    while b:\n        a, b = b, a % b\n    return a",
        "binary_search": "def solve(nums, target):\n    lo, hi = 0, len(nums) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == target:\n            return mid\n        elif nums[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1",
        "sort_descending": "def solve(nums):\n    return sorted(nums, reverse=True)",
        "char_frequency": "def solve(s):\n    freq = {}\n    for c in s:\n        freq[c] = freq.get(c, 0) + 1\n    return freq",
        "power": "def solve(base, exp):\n    result = 1\n    for _ in range(exp):\n        result *= base\n    return result",
        "merge_sorted": "def solve(a, b):\n    result = []\n    i = j = 0\n    while i < len(a) and j < len(b):\n        if a[i] <= b[j]:\n            result.append(a[i])\n            i += 1\n        else:\n            result.append(b[j])\n            j += 1\n    result.extend(a[i:])\n    result.extend(b[j:])\n    return result",
    }

    buggy_solutions = {
        "sum_list": "def solve(nums):\n    return sum(nums) + 1",
        "reverse_string": "def solve(s):\n    return s",
        "max_element": "def solve(nums):\n    return min(nums)",
        "count_vowels": "def solve(s):\n    return sum(1 for c in s if c in 'aeiou')",  # missing .lower()
        "fibonacci": "def solve(n):\n    if n <= 1: return n\n    return solve(n-1) + solve(n-2)",  # correct but slow; works for small n
        "is_palindrome": "def solve(s):\n    return s.lower() == s.lower()[::-1]",  # lowercases when it shouldn't
        "flatten_list": "def solve(nested):\n    result = []\n    for item in nested:\n        if isinstance(item, list):\n            result.extend(item)\n        else:\n            result.append(item)\n    return result",  # only flattens one level
        "unique_elements": "def solve(nums):\n    return list(set(nums))",  # wrong order
        "two_sum": "def solve(nums, target):\n    return [0, 1]",  # always guesses first two
        "gcd": "def solve(a, b):\n    return min(a, b)",
        "binary_search": "def solve(nums, target):\n    for i, n in enumerate(nums):\n        if n == target:\n            return i\n    return -1",  # linear search, works but different approach
        "sort_descending": "def solve(nums):\n    return sorted(nums)",  # ascending instead
        "char_frequency": "def solve(s):\n    return {c: 1 for c in s}",  # always count 1
        "power": "def solve(base, exp):\n    return base * exp",
        "merge_sorted": "def solve(a, b):\n    return sorted(a + b, reverse=True)",  # wrong order
    }

    tid = task["id"]
    if rng.random() < 0.65:
        code = correct_solutions.get(tid, "def solve(*args): pass")
    else:
        code = buggy_solutions.get(tid, "def solve(*args): return None")

    return f"```python\n{code}\n```"


# ---------------------------------------------------------------------------
# Main generation loop
# ---------------------------------------------------------------------------

def generate_dataset(mode: str, rounds: int, seed: int):
    env = CodeGenEnvironment(seed=seed)
    rng = random.Random(seed)

    accepted = []
    rejected = []

    for task in TASKS:
        for r in range(rounds):
            obs = env.reset(task["id"])
            prompt = (
                f"{obs['prompt']}\n\n"
                "Return ONLY the Python function inside a ```python``` code block."
            )

            if mode == "api":
                response = call_claude(prompt)
            else:
                response = simulate_model(prompt, task, rng)

            result = env.step(response)

            record = {
                "task_id": task["id"],
                "round": r,
                "prompt": obs["prompt"],
                "response": response,
                "code": result["code"],
                "pass": result["pass"],
                "tests_passed": result["num_passed"],
                "tests_total": result["num_total"],
            }

            if result["pass"]:
                accepted.append(record)
            else:
                failed_tests = [
                    d for d in result["details"] if not d["pass"]
                ]
                record["rejection_reason"] = result.get("error") or f"Failed {len(failed_tests)}/{result['num_total']} tests"
                record["failed_details"] = failed_tests
                rejected.append(record)

            status = "PASS" if result["pass"] else "FAIL"
            print(f"  [{status}] {task['id']} round {r}: {result['num_passed']}/{result['num_total']} tests")

    return accepted, rejected


def save_dataset(accepted, rejected):
    DATASET_DIR.mkdir(exist_ok=True)

    with open(DATASET_DIR / "accepted.jsonl", "w", encoding="utf-8") as f:
        for record in accepted:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    with open(DATASET_DIR / "rejected.jsonl", "w", encoding="utf-8") as f:
        for record in rejected:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    summary = {
        "total_runs": len(accepted) + len(rejected),
        "accepted": len(accepted),
        "rejected": len(rejected),
        "pass_rate": round(len(accepted) / max(1, len(accepted) + len(rejected)), 4),
        "tasks": list({r["task_id"] for r in accepted + rejected}),
        "per_task": {},
    }
    all_records = accepted + rejected
    for tid in summary["tasks"]:
        task_records = [r for r in all_records if r["task_id"] == tid]
        task_accepted = [r for r in task_records if r["pass"]]
        summary["per_task"][tid] = {
            "runs": len(task_records),
            "accepted": len(task_accepted),
            "rejected": len(task_records) - len(task_accepted),
        }

    with open(DATASET_DIR / "summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print(f"\n{'='*50}")
    print(f"Dataset saved to {DATASET_DIR}/")
    print(f"  Total runs: {summary['total_runs']}")
    print(f"  Accepted:   {summary['accepted']}")
    print(f"  Rejected:   {summary['rejected']}")
    print(f"  Pass rate:  {summary['pass_rate']:.1%}")
    print(f"{'='*50}")

    return summary


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic code dataset")
    parser.add_argument("--mode", choices=["sim", "api"], default="sim",
                        help="sim = simulated model, api = Claude API")
    parser.add_argument("--rounds", type=int, default=5,
                        help="Number of rounds per task")
    parser.add_argument("--seed", type=int, default=42,
                        help="Random seed for reproducibility")
    args = parser.parse_args()

    print(f"Mode: {args.mode} | Rounds per task: {args.rounds} | Seed: {args.seed}")
    print(f"Tasks: {len(TASKS)}\n")

    accepted, rejected = generate_dataset(args.mode, args.rounds, args.seed)
    save_dataset(accepted, rejected)


if __name__ == "__main__":
    main()
