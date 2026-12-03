"""Verifier: runs generated code against test cases in a sandbox."""

import json
import re
import traceback


def extract_function(response: str) -> str:
    """Extract Python function from model response.

    Looks for ```python ... ``` blocks first, then bare def statements.
    """
    patterns = [
        r"```python\s*\n(.*?)```",
        r"```\s*\n(.*?)```",
    ]
    for pat in patterns:
        match = re.search(pat, response, re.DOTALL)
        if match:
            return match.group(1).strip()
    if "def solve" in response:
        lines = response.split("\n")
        code_lines = []
        capture = False
        for line in lines:
            if line.strip().startswith("def solve"):
                capture = True
            if capture:
                if code_lines and line.strip() and not line.startswith((" ", "\t")) and not line.strip().startswith("def"):
                    break
                code_lines.append(line)
        return "\n".join(code_lines).strip()
    return response.strip()


def verify(code: str, test_cases: list[dict]) -> dict:
    """Run code against test cases. Returns {pass, results, error}."""
    results = []
    try:
        namespace = {}
        exec(code, namespace)  # noqa: S102
        if "solve" not in namespace:
            return {
                "pass": False,
                "error": "No function named 'solve' found in code",
                "results": [],
            }
    except Exception as e:
        return {
            "pass": False,
            "error": f"Code failed to compile: {e}",
            "results": [],
        }

    all_pass = True
    for i, tc in enumerate(test_cases):
        args = tc["input"]
        expected = tc["expected"]
        try:
            actual = namespace["solve"](*args)
            passed = actual == expected
            results.append({
                "test": i,
                "input": args,
                "expected": expected,
                "actual": actual,
                "pass": passed,
            })
            if not passed:
                all_pass = False
        except Exception as e:
            results.append({
                "test": i,
                "input": args,
                "expected": expected,
                "error": str(e),
                "pass": False,
            })
            all_pass = False

    return {"pass": all_pass, "results": results, "error": None}


def verify_task(response: str, test_cases: list[dict]) -> dict:
    """Full pipeline: extract code from response, then verify."""
    code = extract_function(response)
    if not code:
        return {
            "pass": False,
            "error": "Could not extract code from response",
            "code": "",
            "results": [],
        }
    result = verify(code, test_cases)
    result["code"] = code
    return result
