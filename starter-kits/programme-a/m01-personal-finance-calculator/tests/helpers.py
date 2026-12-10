"""Run finance.py as a real program, feed it input and read what it prints."""

import re
import subprocess
import sys
from pathlib import Path

PROGRAM = Path(__file__).resolve().parent.parent / "finance.py"
NUMBER = r"-?R? ?-?[\d ,]*\d(?:\.\d+)?"

POSITIVE = "You have money remaining."
ZERO = "Your income and expenses are equal."
NEGATIVE = "Your expenses exceed your income."


def run(*lines: str, timeout: float = 5.0) -> str:
    """Run the program with the given lines of input and return everything it printed."""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input="\n".join(lines) + "\n",
        capture_output=True, text=True, timeout=timeout,
    )
    assert "Traceback" not in result.stderr, (
        "The program crashed. Its error output was:\n" + result.stderr)
    return result.stdout


def value(output: str, label: str) -> float:
    """Find 'label: number' in the output and return the number."""
    match = re.search(rf"{re.escape(label)}\s*:\s*({NUMBER})", output, re.IGNORECASE)
    assert match, f"Could not find a line starting '{label}:' followed by a number"
    text = match.group(1).replace("R", "").replace(" ", "").replace(",", "")
    return float(text)


def status(output: str) -> str:
    found = [s for s in (POSITIVE, ZERO, NEGATIVE) if s.lower() in output.lower()]
    assert len(found) == 1, f"Expected exactly one balance status sentence, found {found}"
    return found[0]
