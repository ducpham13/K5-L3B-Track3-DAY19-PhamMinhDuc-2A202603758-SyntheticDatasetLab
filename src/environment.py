"""Environment: wraps tasks into a reset/step loop for a model."""

import random
from tasks import TASKS
from verifier import verify_task


class CodeGenEnvironment:
    """Environment where a model generates code and gets verified."""

    def __init__(self, tasks=None, seed=42):
        self.tasks = tasks or TASKS
        self.rng = random.Random(seed)

    def reset(self, task_id: str | None = None) -> dict:
        """Pick a task (or specify one) and return the prompt."""
        if task_id:
            self.current = next(t for t in self.tasks if t["id"] == task_id)
        else:
            self.current = self.rng.choice(self.tasks)
        return {
            "task_id": self.current["id"],
            "prompt": self.current["prompt"],
            "num_tests": len(self.current["test_cases"]),
        }

    def step(self, model_response: str) -> dict:
        """Verify model response against current task's test cases."""
        result = verify_task(model_response, self.current["test_cases"])
        return {
            "task_id": self.current["id"],
            "pass": result["pass"],
            "code": result.get("code", ""),
            "error": result.get("error"),
            "num_passed": sum(1 for r in result["results"] if r["pass"]),
            "num_total": len(self.current["test_cases"]),
            "details": result["results"],
        }
