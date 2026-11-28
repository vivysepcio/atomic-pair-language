# Atomic Pair Language

An experimental programming language project built around recursive atomic pair data structures.

## Development environment

The project uses uv for Python environment and dependency management.

```bash
uv sync
```

## Usage

```python
from atomic_pair_language.values import parse_value

value = parse_value("((1, 3), (4, 5))")

print(value.sum())
print(value.min())
print(value.max())
print(value.length())
print(value.average())
```

## Testing

The current version retains the original academic test structure.

```bash
uv run python tests/test.py
```
