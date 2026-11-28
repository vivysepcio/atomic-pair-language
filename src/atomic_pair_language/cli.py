import argparse
from pathlib import Path

from .runtime import Interpreter
from .values import parse_value


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Atomic Pair Language Interpreter"
    )

    parser.add_argument(
        "program",
        type=Path,
        help="Path to the source program"
    )

    args = parser.parse_args()

    source = args.program.read_text(encoding="utf-8")
    program = parse_value(source)

    print(program)

    interpreter = Interpreter()
    interpreter.run(program)

    return 0
