# Atomic Pair Language

An experimental programming language project built around recursive atomic pair data structures.

## Features

- Recursive data structures based on `Value`, `Atom`, and `Pair`.
- Namespaces and nested scopes.
- Code blocks with local scopes.
- Conversion of human-readable arithmetic expressions into atomic pair representations.
- Variable declaration and assignment.
- Function declaration, invocation, and return values.
- Conditional statements (`if-else`).
- `for` loops.
- Arithmetic and comparison operations.
- Standard input and output.
- Program generation using atomic pair structures.

## Development environment

The project uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

```bash
uv sync
```

## Usage

### Command-line interface

Run an Atomic Pair Language program:

```bash
uv run apl examples/combinatorics.ap
```

Alternatively, run the package directly:

```bash
uv run python -m atomic_pair_language examples/combinatorics.ap
```

Display available command-line arguments:

```bash
uv run apl --help
```

### Python interface

The parser and interpreter can also be used directly from Python:

```python
from atomic_pair_language.runtime import Interpreter
from atomic_pair_language.values import parse_value

program = parse_value("(out, (2 + 3))")

interpreter = Interpreter()
interpreter.run(program)
```

Expected output:

```text
5.0
```

### Program generation

The project includes a script for generating an example program based on atomic pair structures.

```bash
uv run python scripts/ap_code_generator.py
```

The generated program is saved to `examples/combinatorics.ap`.

The example demonstrates factorial, permutation, arrangement, and combination calculations using the language's supported constructs.

## Arithmetic expression detection

The parser uses the following regular expression to identify potential arithmetic expressions:

```regex
^(?=.*[+\-*/])(?=.*[a-zA-Z0-9()])[a-zA-Z0-9._+\-*/()\s]+$
```

### Regular expression breakdown

| Pattern | Description |
|---|---|
| `^` | Matches the beginning of the string. |
| `(?=.*[+\-*/])` | Requires at least one arithmetic operator. |
| `(?=.*[a-zA-Z0-9()])` | Requires at least one Latin letter, digit, or parenthesis. |
| `[a-zA-Z0-9._+\-*/()\s]+` | Allows Latin letters, digits, decimal points, underscores, arithmetic operators, parentheses, and whitespace. |
| `$` | Matches the end of the string or the position immediately before a final newline. |

The regular expression identifies potential arithmetic expressions but does not validate their grammatical correctness.

Detected expressions are subsequently converted into recursive atomic pair structures by the arithmetic expression parser.

Function calls are not supported within the human-readable arithmetic expression syntax.

## Testing

The original academic tests for numerical atomic pair structures are preserved in the `v0.1.0` Git tag.

The current interpreter implementation can be manually tested using the provided example program:

```bash
uv run apl examples/combinatorics.ap
```
