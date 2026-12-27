"""The whole suite in one command: spread over workers first, then what needs a quiet machine.

``uv run python <this file>`` runs pytest twice: with ``-n`` workers everything
that is not marked ``alone``, then the tests marked ``alone`` one after the
other (in one worker, so that they find the builds of its tree). Whatever else
is given goes to both, such as ``-q``, ``-k can`` or a file; the exit code is
the first one that is not 0.

looper-py, looper-srv (``conformance/``) and looper-docs hold the same copy of
this file; change all three.
"""

from __future__ import annotations

import argparse
import subprocess
import sys

#: Eight simulations, their servers and their tests keep 16 threads busy.
WORKERS = 8
#: pytest found no test for one of the two runs, which is no failure.
NO_TESTS = 5


def _run(workers: int, marks: str, arguments: list[str]) -> int:
    """One pytest run; its exit code."""
    chosen = ["-n", str(workers), "--dist", "loadgroup", "-m", marks]
    done = subprocess.run([sys.executable, "-m", "pytest", *chosen, *arguments], check=False)
    return 0 if done.returncode == NO_TESTS else done.returncode


def main() -> int:
    """Run both parts, the second one also when the first one failed."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("-n", type=int, default=WORKERS, help=f"workers (default: {WORKERS})")
    parser.add_argument("-m", default="", help="a mark expression, as pytest's own -m")
    options, arguments = parser.parse_known_args()
    also = f" and ({options.m})" if options.m else ""
    spread = _run(options.n, f"not alone{also}", arguments)
    alone = _run(1, f"alone{also}", arguments)
    return spread or alone


if __name__ == "__main__":
    sys.exit(main())
