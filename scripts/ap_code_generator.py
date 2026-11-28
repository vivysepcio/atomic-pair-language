from pathlib import Path

from atomic_pair_language.values import Atom, Pair

file_path = (
    Path(__file__).resolve().parents[1]
    / "examples"
    / "combinatorics.ap"
)


def generate_list(objs: list[str]) -> str:
    """
    Generates a nested linked list structure based on atomic pairs.

    Given a list of strings, each string is wrapped in an `Atom` object and
    linked together as nested `Pair` objects, following a structure similar
    to a singly linked list. The generated list has the form:
    `Pair(Atom(value), None | Pair(...))`, where the last element points to
    `Atom("null")` if there are no further pairs.

    Args:
        objs (list[str]): A list of strings to be wrapped in `Atom` objects
                          and linked in nested `Pair` objects.

    Returns:
        str: A string representation of the generated `Pair` structure,
             or "null" if the input list is empty.
    """
    result = None

    for obj in reversed(objs):
        if result is None:
            result = Pair(Atom(obj), Atom("null"))

        else:
            result = Pair(Atom(obj), result)

    return str(result) if result is not None else "null"


def generate_block(commands: list[str]) -> str:
    """
    Generates a block structure encapsulating a list of commands.

    This function takes a list of command strings, wraps them in a nested
    linked list format (via `generate_list`), and embeds the entire structure
    within a `Pair` object. The `Pair` structure has the form:
    `Pair(Atom("block"), Atom(generate_list(commands)))`, where
    `generate_list(commands)` produces a linked list-like sequence of `Pair`
    objects for each command.

    Args:
        commands (list[str]): A list of command strings to be encapsulated
                              in the block structure.

    Returns:
        str: A string representation of the `Pair` structure representing
             the block, containing the linked list of commands.
    """
    return str(Pair(Atom("block"), Atom(generate_list(commands))))


def generate_function(name: str, func_type: str, args: list[str], body: list[str]) -> str:
    """
    Generates a structured representation of a function definition.

    This function creates a structured representation of a function
    definition with a given name, type, arguments, and body. The structure
    is built using nested `Pair` objects to encapsulate the function components,
    forming a format like:

    `Pair(Atom("def"), Pair(Pair(Atom(name), Atom(func_type)), Pair(Atom(generate_list(args)), Atom(generate_block(body)))))`

    where:

    - `name` and `func_type` are atomic elements,
    - `generate_list(args)` generates a linked list of function arguments,
    - `generate_block(body)` generates a block structure for the function body.

    Args:
        name (str): The name of the function.
        func_type (str): The return type of the function.
        args (list[str]): A list of argument names for the function.
        body (list[str]): A list of statements representing the function body.

    Returns:
        str: A string representation of the `Pair` structure encapsulating
             the function definition.
    """
    return str(
        Pair(
            Atom("def"),
            Pair(
                Pair(Atom(name), Atom(func_type)),
                Pair(Atom(generate_list(args)), Atom(generate_block(body))),
            ),
        )
    )


def generate_var(name: str, var_type: str, value: str) -> str:
    """
    Generates a structured representation of a variable declaration.

    This function creates a structured representation for declaring a variable
    with a specified name, type, and initial value. The representation is
    constructed using nested `Pair` objects to encapsulate each component,
    following the format:

    `Pair(Atom("var"), Pair(Atom(name), Pair(Atom(var_type), Atom(value))))`

    where:

    - `name` is the variable's name,
    - `var_type` specifies the type of the variable,
    - `value` is the initial value assigned to the variable.

    Args:
        name (str): The name of the variable.
        var_type (str): The type of the variable ("float" or "str").
        value (str): The initial value assigned to the variable.

    Returns:
        str: A string representation of the `Pair` structure for the variable declaration.
    """
    return str(Pair(Atom("var"), Pair(Atom(name), Pair(Atom(var_type), Atom(value)))))


def generate_for(
    iter_name: str, iter_start: str, statement: str, iter_step: str, body: list[str]
) -> str:
    """
    Generates a structured representation of a `for` loop.

    This function creates a structured representation of a `for` loop with
    specified iteration parameters and loop body statements. The representation
    is constructed using nested `Pair` objects to encapsulate each loop component,
    formatted as:

    `Pair(Atom("for"), Pair(Pair(Atom(iter_name), Atom(iter_start)), Pair(Atom(statement), Pair(Atom(iter_step), Atom(generate_block(body)))))`

    where:

    - `iter_name` is the loop variable's name,
    - `iter_start` is the starting value of the loop variable,
    - `statement` defines the loop condition,
    - `iter_step` specifies the increment or step expression,
    - `generate_block(body)` represents the list of statements to be executed
      within the loop body.

    Args:
        iter_name (str): The name of the loop variable.
        iter_start (str): The starting value of the loop variable.
        statement (str): The condition for loop continuation.
        iter_step (str): The step or increment expression for the loop variable.
        body (list[str]): A list of statements to be executed in the loop body.

    Returns:
        str: A string representation of the `Pair` structure representing the `for` loop.
    """
    return str(
        Pair(
            Atom("for"),
            Pair(
                Pair(Atom(iter_name), Atom(iter_start)),
                Pair(Atom(statement), Pair(Atom(iter_step), Atom(generate_block(body)))),
            ),
        )
    )


var_result = generate_var("result", "float", "1")

factorial_for = generate_for("i", "1", "(<=, n)", "(+, 1)", ["(=, (result, result * i))"])

factorial_func = generate_function(
    "factorial", "float", ["(n, float)"], [var_result, factorial_for, "(return, result)"]
)

permutation_return = f"(return, (factorial, {generate_list(['n'])}))"

permutation_func = generate_function(
    "permutation",
    "float",
    ["(n, float)"],
    [
        f"(if, ((<, (0, n)), ({generate_block([permutation_return])}, {generate_block(['(return, 0)'])})))"
    ],
)

accommodation_return = (
    f"(return, (/, ((factorial, {generate_list(['n'])}), (factorial, {generate_list(['n - k'])}))))"
)

accommodation_func = generate_function(
    "accommodation",
    "float",
    ["(n, float)", "(k, float)"],
    [
        f"(if, ((<=, (k, n)), ({generate_block([accommodation_return])}, {generate_block(['(return, 0)'])})))"
    ],
)

combination_return = f"(return, (/, ((accommodation,{generate_list(['n', 'k'])}), (permutation,{generate_list(['k'])}))))"

combination_func = generate_function(
    "combination",
    "float",
    ["(n, float)", "(k, float)"],
    [
        f"(if, ((<=, (k, n)), ({generate_block([combination_return])}, {generate_block(['(return, 0)'])})))"
    ],
)

program = generate_block(
    [
        factorial_func,
        permutation_func,
        accommodation_func,
        combination_func,
        f"(out, (permutation,{generate_list(['input'])}))",
        f"(out, (accommodation,{generate_list(['input', 'input'])}))",
        f"(out, (combination,{generate_list(['input', 'input'])}))",
    ]
)


if __name__ == "__main__":
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(program)

    print(program)

