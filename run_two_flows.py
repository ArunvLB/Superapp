"""
Utility runner: executes flow_quick_quote_run.py followed by flow_service_UsedCar_dealer.py.
Uses the same Python interpreter for both to keep environment consistent.
"""

import subprocess
import sys
from pathlib import Path


def run_script(name: str) -> None:
    path = Path(__file__).parent / name
    print(f"[runner] starting {path}")
    subprocess.run([sys.executable, str(path)], check=True)
    print(f"[runner] finished {path}")


if __name__ == "__main__":
    run_script("flow_quick_quote_run.py")
    run_script("flow_service_UsedCar_dealer.py")
