"""Bank of algorithmic tasks with test cases."""

TASKS = [
    {
        "id": "sum_list",
        "prompt": "Write a Python function `solve(nums: list[int]) -> int` that returns the sum of all elements in the list.",
        "test_cases": [
            {"input": [[1, 2, 3]], "expected": 6},
            {"input": [[]], "expected": 0},
            {"input": [[-1, 1]], "expected": 0},
            {"input": [[100]], "expected": 100},
            {"input": [[1, -2, 3, -4, 5]], "expected": 3},
        ],
    },
    {
        "id": "reverse_string",
        "prompt": "Write a Python function `solve(s: str) -> str` that returns the reversed string.",
        "test_cases": [
            {"input": ["hello"], "expected": "olleh"},
            {"input": [""], "expected": ""},
            {"input": ["a"], "expected": "a"},
            {"input": ["abcde"], "expected": "edcba"},
        ],
    },
    {
        "id": "max_element",
        "prompt": "Write a Python function `solve(nums: list[int]) -> int` that returns the maximum element. The list is guaranteed non-empty.",
        "test_cases": [
            {"input": [[3, 1, 2]], "expected": 3},
            {"input": [[5]], "expected": 5},
            {"input": [[-1, -5, -2]], "expected": -1},
            {"input": [[0, 0, 0]], "expected": 0},
        ],
    },
    {
        "id": "count_vowels",
        "prompt": "Write a Python function `solve(s: str) -> int` that counts the number of vowels (a, e, i, o, u, case-insensitive) in the string.",
        "test_cases": [
            {"input": ["hello"], "expected": 2},
            {"input": ["AEIOU"], "expected": 5},
            {"input": ["xyz"], "expected": 0},
            {"input": [""], "expected": 0},
            {"input": ["Python"], "expected": 1},
        ],
    },
    {
        "id": "fibonacci",
        "prompt": "Write a Python function `solve(n: int) -> int` that returns the n-th Fibonacci number (0-indexed: F(0)=0, F(1)=1, F(2)=1, ...).",
        "test_cases": [
            {"input": [0], "expected": 0},
            {"input": [1], "expected": 1},
            {"input": [2], "expected": 1},
            {"input": [5], "expected": 5},
            {"input": [10], "expected": 55},
        ],
    },
    {
        "id": "is_palindrome",
        "prompt": "Write a Python function `solve(s: str) -> bool` that returns True if the string is a palindrome (case-sensitive), False otherwise.",
        "test_cases": [
            {"input": ["racecar"], "expected": True},
            {"input": ["hello"], "expected": False},
            {"input": [""], "expected": True},
            {"input": ["a"], "expected": True},
            {"input": ["abba"], "expected": True},
            {"input": ["Racecar"], "expected": False},
        ],
    },
    {
        "id": "flatten_list",
        "prompt": "Write a Python function `solve(nested: list) -> list` that flattens a nested list of integers into a single list. Example: [[1,2],[3,[4,5]]] -> [1,2,3,4,5].",
        "test_cases": [
            {"input": [[[1, 2], [3, 4]]], "expected": [1, 2, 3, 4]},
            {"input": [[1, [2, [3, [4]]]]], "expected": [1, 2, 3, 4]},
            {"input": [[]], "expected": []},
            {"input": [[[1]]], "expected": [1]},
        ],
    },
    {
        "id": "unique_elements",
        "prompt": "Write a Python function `solve(nums: list[int]) -> list[int]` that returns unique elements in the order they first appear.",
        "test_cases": [
            {"input": [[1, 2, 2, 3, 1]], "expected": [1, 2, 3]},
            {"input": [[]], "expected": []},
            {"input": [[5, 5, 5]], "expected": [5]},
            {"input": [[1, 2, 3]], "expected": [1, 2, 3]},
        ],
    },
    {
        "id": "two_sum",
        "prompt": "Write a Python function `solve(nums: list[int], target: int) -> list[int]` that returns the indices of two numbers that add up to target. Return them in ascending order. Exactly one solution exists.",
        "test_cases": [
            {"input": [[2, 7, 11, 15], 9], "expected": [0, 1]},
            {"input": [[3, 2, 4], 6], "expected": [1, 2]},
            {"input": [[1, 5, 3, 7], 8], "expected": [1, 2]},
        ],
    },
    {
        "id": "gcd",
        "prompt": "Write a Python function `solve(a: int, b: int) -> int` that returns the greatest common divisor of two positive integers.",
        "test_cases": [
            {"input": [12, 8], "expected": 4},
            {"input": [7, 13], "expected": 1},
            {"input": [100, 25], "expected": 25},
            {"input": [1, 1], "expected": 1},
            {"input": [48, 18], "expected": 6},
        ],
    },
    {
        "id": "binary_search",
        "prompt": "Write a Python function `solve(nums: list[int], target: int) -> int` that performs binary search on a sorted list and returns the index of target, or -1 if not found.",
        "test_cases": [
            {"input": [[1, 3, 5, 7, 9], 5], "expected": 2},
            {"input": [[1, 3, 5, 7, 9], 4], "expected": -1},
            {"input": [[2], 2], "expected": 0},
            {"input": [[], 1], "expected": -1},
            {"input": [[1, 2, 3, 4, 5], 1], "expected": 0},
        ],
    },
    {
        "id": "sort_descending",
        "prompt": "Write a Python function `solve(nums: list[int]) -> list[int]` that returns the list sorted in descending order.",
        "test_cases": [
            {"input": [[3, 1, 2]], "expected": [3, 2, 1]},
            {"input": [[]], "expected": []},
            {"input": [[5]], "expected": [5]},
            {"input": [[1, 1, 1]], "expected": [1, 1, 1]},
            {"input": [[-3, -1, -2]], "expected": [-1, -2, -3]},
        ],
    },
    {
        "id": "char_frequency",
        "prompt": "Write a Python function `solve(s: str) -> dict` that returns a dictionary mapping each character to its frequency.",
        "test_cases": [
            {"input": ["aab"], "expected": {"a": 2, "b": 1}},
            {"input": [""], "expected": {}},
            {"input": ["abc"], "expected": {"a": 1, "b": 1, "c": 1}},
        ],
    },
    {
        "id": "power",
        "prompt": "Write a Python function `solve(base: int, exp: int) -> int` that returns base raised to the power of exp (exp >= 0), without using ** or pow.",
        "test_cases": [
            {"input": [2, 3], "expected": 8},
            {"input": [5, 0], "expected": 1},
            {"input": [3, 4], "expected": 81},
            {"input": [1, 100], "expected": 1},
            {"input": [0, 5], "expected": 0},
        ],
    },
    {
        "id": "merge_sorted",
        "prompt": "Write a Python function `solve(a: list[int], b: list[int]) -> list[int]` that merges two sorted lists into one sorted list.",
        "test_cases": [
            {"input": [[1, 3, 5], [2, 4, 6]], "expected": [1, 2, 3, 4, 5, 6]},
            {"input": [[], [1, 2]], "expected": [1, 2]},
            {"input": [[1, 2], []], "expected": [1, 2]},
            {"input": [[], []], "expected": []},
            {"input": [[1, 1], [1, 1]], "expected": [1, 1, 1, 1]},
        ],
    },
]
