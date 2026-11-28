from ..values import Atom, Pair, Value


class Interpreter:
    def __init__(self):
        # dict is namespace
        # Added and removed when processing "block"
        self.__list_var = list()  # dict[name] = ["type", "value"]
        self.__list_func = list()  # dict[name] = ["type", ["args"], value: Value* (block)]
        self.__current_var_scope = dict()  # current variables scope from the namespaces
        self.__current_func_scope = dict()  # current functions scope from the namespaces

    @staticmethod
    def __merge_namespaces(namespaces) -> dict:
        """
        Merge multiple namespaces into a single dictionary.

        This function takes a list of namespaces and iterates through them
        in reverse order, aggregating unique names into a result dictionary.
        It ensures that the most recently defined values take precedence in
        case of name conflict.

        Args:
            namespaces (list): A list of namespaces to be merged, where each
            namespace is a dictionary containing names and their
            corresponding values.

        Returns:
            dict: A dictionary containing unique names from the merged
            namespaces, where each key is a name and each value is the
            corresponding value from the namespaces.
        """
        result = {}

        for scope in reversed(namespaces):
            for name in scope:
                if name not in result:
                    result[name] = scope[name]

        return result

    def __update_current_var_scope(self):
        """
        Update the current variables scope from the namespaces.

        This function traverses the namespaces in reverse order,
        aggregating unique variables into a result dictionary. It ensures
        that the most recently defined values take precedence in case of
        variable name conflict.
        """
        self.__current_var_scope = self.__merge_namespaces(self.__list_var)

    def __update_current_func_scope(self):
        """
        Update the current functions scope from the namespaces.

        This function traverses the namespaces in reverse order,
        aggregating unique functions into a result dictionary. It ensures
        that the most recently defined functions take precedence in case of
        name conflict.
        """
        self.__current_func_scope = self.__merge_namespaces(self.__list_func)

    def __add_var(self, var: Value) -> None:
        """
        Adds a variable to the current namespace.

        Input Requirement:
            Pair(Atom("name"), Pair(Atom("type"), Atom("value") or pair_expression))

            where:

            - pair_expression is an algebraic expression or a function call written in the atomic pair language.

            If the value is "input", an interactive prompt will be offered from the command line.
        """
        # Checking structure and types compliance
        if not isinstance(var, Pair):
            obj = var
            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

        if not isinstance(var.left, Atom):
            obj = var.left
            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

        if not isinstance(var.right, Pair):
            obj = var.right
            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

        if not isinstance(var.right.left, Atom):
            obj = var.right.left
            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

        # Realization of adding a var
        name = var.left.value
        var_type = var.right.left.value
        value = self.__calculate(var.right.right)

        if name in self.__list_var[-1]:
            obj = var
            raise RuntimeError(
                f"Attempting to declare a variable that has already been declared\n{obj}"
            )

        if value == "input":
            value = input(f"Enter {name} value ({var_type}): ")

        if var_type == "float":
            if not value.replace(".", "").replace("-", "").isdigit():
                raise TypeError(f"Expected var type float, but '{value}' is not float")

        self.__list_var[-1][name] = [var_type, value]
        self.__update_current_var_scope()

    def __add_func(self, func: Value):
        """
        Adds a variable to the current namespace.

        Input Requirement:
            Pair(Pair(Atom("name"), Atom("name")), Pair(args_list, func_body))

            where:

            - args_list is a list of parameters (name and type, enclosed in a Pair) that the function accepts,
            written in the atomic pair language.

            - func_body is a command or block of commands written in the atomic pair language.
        """
        # Checking structure and types compliance
        if not isinstance(func, Pair):
            obj = func
            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

        if not isinstance(func.left, Pair):
            obj = func.left
            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

        if not isinstance(func.left.left, Atom):
            obj = func.left.left
            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

        if not isinstance(func.left.right, Atom):
            obj = func.left.right
            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

        if not isinstance(func.right, Pair):
            obj = func.right
            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

        if not isinstance(func.right.right, Pair):
            obj = func.right.right
            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

        # Realization of adding a function
        name = func.left.left.value
        func_type = func.left.right.value
        args = []
        body = func.right.right

        if name in self.__list_func[-1]:
            obj = func
            raise RuntimeError(
                f"Attempting to declare a function that has already been declared\n{obj}"
            )

        args_list = func.right.left

        while isinstance(args_list, Pair):
            # Checking structure and types compliance
            if not isinstance(args_list.left, Pair):
                obj = args_list.left
                raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

            if not isinstance(args_list.left.left, Atom):
                obj = args_list.left.left
                raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

            if not isinstance(args_list.left.right, Atom):
                obj = args_list.left.right
                raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

            arg_name = args_list.left.left.value
            arg_type = args_list.left.right.value

            args.append((arg_name, arg_type))
            args_list = args_list.right

        if args_list is not None:
            message = f"Warning: {args_list} {type(args_list)} has been processed as None\n{func}"
            print("\033[33m" + message + "\033[0m")

        self.__list_func[-1][name] = [func_type, args, body]
        self.__update_current_func_scope()

    def __calculate(self, value: Value) -> str | None:
        """
        Calculates the value of the passed ‘Value’.

        Args:
            value (Value): calculated ‘Value’.

        Returns:
            Calculation string value (can be None).
        """
        if isinstance(value, Atom):
            value = self.__current_var_scope.get(value.value, value.value)
            return value[1] if isinstance(value, list) else value

        if isinstance(value, Pair):
            if not isinstance(value.left, Atom):
                obj = value.left
                raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

            func: Pair | None = value.contains_func_call(self.__current_func_scope)

            while func is not None:
                func_result = self.__call_func(str(func.left), func.right)

                if func is value:
                    return func_result

                atom_result = Atom(func_result) if func_result is not None else None

                value = value.replace_func(func, atom_result)
                func = value.contains_func_call(self.__current_func_scope)

            for var in self.__current_var_scope:
                value = value.replace_var(var, self.__current_var_scope[var][1])

            return str(value.calc())

    def __compare(self, op: Atom, left: Value = None, right: Value = None) -> bool:
        """
        Evaluate a comparison operation between two values or return a boolean constant.

        This function performs a comparison between `left` and `right` values based on
        the specified comparison operator `op`. If either `left` or `right` is `None`,
        the function returns a constant boolean based on `op` ("true" or "false").
        Otherwise, it calculates and compares the evaluated values of `left` and `right`.
        Numeric strings are automatically converted to floats to allow for numeric comparison.

        Args:
            op (Atom): The comparison operator, which can be one of the following:

                - "true" or "false" for boolean constants

                - "<", ">", "<=", ">=", "==", "!=" for comparisons

            left (Value, optional): The left operand to be compared. Defaults to None.
            right (Value, optional): The right operand to be compared. Defaults to None.

        Returns:
            bool: The result of the comparison, or the constant boolean value if `left`
            or `right` is None and `op` is "true" or "false".
        """
        op = op.value

        if left is None or right is None:
            match op:
                case "true":
                    return True
                case "false":
                    return False
                case _:
                    raise ValueError(f"Comparison statement {op} is not supported")

        left = self.__calculate(left)
        right = self.__calculate(right)

        if left.replace(".", "").replace("-", "").isdigit():
            if right.replace(".", "").replace("-", "").isdigit():
                left = float(left)
                right = float(right)

        match op:
            case "<":
                return left < right
            case ">":
                return left > right
            case "<=":
                return left <= right
            case ">=":
                return left >= right
            case "==":
                return left == right
            case "!=":
                return left != right
            case _:
                raise ValueError(f"Comparison operation {op} is not supported")

    def __out(self, value: Value) -> None:
        """
        Outputs the provided object of type "Value" to the terminal.

        Args:
            value: The object to be printed.
        """

        value = self.__calculate(value)

        print(value, sep="")

    def __call_func(self, func_name: str, args: Value) -> str | None:
        """
        Invoke a function by its name with the provided arguments.

        This function retrieves a function from the current function scope using
        the provided `func_name` and attempts to call it with the specified `args`.
        It processes the arguments as pairs and checks if the number of arguments
        matches the function's parameter requirements. If any mismatches or errors
        occur, appropriate exceptions are raised.

        Args:

            func_name (str): The name of the function to be called.

            args (Value): The arguments to be passed to the function, expected to
                be provided as a linked structure (Pair).

        Returns:
            str | None: The result of the function call as a string, or `None`
            if the function does not return a value.
        """
        func: list | None = self.__current_func_scope.get(func_name, None)

        if func is None:
            raise ValueError(f"Function {func_name} not found.\n({func_name}, {args})")

        func_block = func[2]
        func_param = func[1]
        func_args = []

        cur = args

        while isinstance(cur, Pair):
            func_args.append(cur.left)
            cur = cur.right

        if cur is not None:
            message = f"Warning: {cur} ({type(cur)}) has been processed as None\n{args}"
            print("\033[33m" + message + "\033[0m")

        if len(func_args) != len(func_param):
            raise ValueError(
                f"Expected {len(func_param)} function arguments, but found {len(func_args)}\n{args}"
            )

        for i in range(len(func_param) - 1, -1, -1):
            init_arg = Pair(
                Atom("var"),
                Pair(Atom(func_param[i][0]), Pair(Atom(func_param[i][1]), func_args[i])),
            )

            func_block = Pair(func_block.left, Pair(init_arg, func_block.right))

        return self.run(func_block)

    def run(self, program: Value) -> str | None:
        """
        Executes the given code.

        Args:
            program (Value): code based on atomic pairs.

        Returns:
            The result of executing the code (can be None )
        """
        if isinstance(program, Atom):
            self.__out(program)

            return

        if isinstance(program, Pair):
            if isinstance(program.left, Atom):
                cmd = program.left.value

                match cmd:
                    case "var":
                        self.__add_var(program.right)
                        return

                    case "def":
                        self.__add_func(program.right)
                        return

                    case "out":
                        self.__out(program.right)
                        return

                    case "return":
                        return self.__calculate(program.right)

                    # Input (if, (statement: Value, (body_true: Value, body_else: Value | None)))
                    # Statement (op: Atom, (left: Value, right: Value)) or Atom("true" or "false")
                    case "if":
                        if not isinstance(program.right, Pair):
                            obj = program.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.right, Pair):
                            obj = program.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        statement = None

                        if isinstance(program.right.left, Atom):
                            statement = self.__compare(program.right.left)

                        elif isinstance(program.right.left, Pair):
                            if not isinstance(program.right.left.left, Atom):
                                obj = program.right
                                raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

                            if not isinstance(program.right.left.right, Pair):
                                obj = program.right
                                raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                            statement = self.__compare(
                                program.right.left.left,
                                program.right.left.right.left,
                                program.right.left.right.right,
                            )

                        if statement is None:
                            raise ValueError(f"Invalid statement.\n{program}")

                        if statement:
                            return self.run(program.right.right.left)
                        else:
                            if program.right.right.right is not None:
                                return self.run(program.right.right.right)

                        return

                    # Input (block, (null | (head: Value*, null || (...))))
                    case "block":
                        if not isinstance(program.right, Pair):
                            obj = program.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        commands = program.right
                        self.__list_var.append({})
                        self.__list_func.append({})

                        result = None

                        while isinstance(commands, Pair):
                            result = self.run(commands.left)

                            if result is not None:
                                break

                            commands = commands.right

                        if len(self.__list_var.pop()) != 0:
                            self.__update_current_var_scope()

                        if len(self.__list_func.pop()) != 0:
                            self.__update_current_func_scope()

                        if commands is not None and result is None:
                            message = f"Warning: {commands} ({type(commands)}) has been processed as None\n{program}"
                            print("\033[33m" + message + "\033[0m")

                        return result

                    case "=":
                        exp = program.right

                        # Checking structure and types compliance
                        if not isinstance(exp, Pair):
                            obj = exp
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(exp.left, Atom):
                            obj = exp.left
                            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

                        # Realization
                        var = exp.left.value

                        if var in self.__current_var_scope:
                            value = self.__calculate(exp.right)

                            if self.__current_var_scope[var][0] == "float":
                                if not (
                                    value is None
                                    or value.replace(".", "").replace("-", "").isdigit()
                                ):
                                    raise TypeError(
                                        f"Expected var type float, but '{value}' is not float"
                                    )

                            self.__current_var_scope[var][1] = value

                            return

                        raise ValueError(f"Var '{var}' not found")

                    # Input ((iter_name, iter_start), (statement: Pair, (iter_step: Pair, body: Value*))
                    # Statement (< or <= or > or >= or == or !=, other: Atom | Pair (operation))
                    # Iter_step (+ or - or * or /, other: Atom | Pair (operation))
                    case "for":
                        # Checking structure and types compliance
                        if not isinstance(program.right, Pair):
                            obj = program.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.left, Pair):
                            obj = program.right.left
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.left.left, Atom):
                            obj = program.right.left.left
                            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.left.right, Atom):
                            obj = program.right.left.right
                            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.right, Pair):
                            obj = program.right.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.right.left, Pair):
                            obj = program.right.right.left
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.right.right, Pair):
                            obj = program.right.right.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.right.right.left, Pair):
                            obj = program.right.right.right.left
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        if not isinstance(program.right.right.right.right, Pair):
                            obj = program.right.right.right.right
                            raise TypeError(f"Expected Pair, but found {type(obj)}\n{obj}")

                        # Realization of "for"
                        iter_name = program.right.left.left
                        iter_start = program.right.left.right
                        body = program.right.right.right.right
                        statement = program.right.right.left
                        iter_step = program.right.right.right.left

                        if not isinstance(statement.left, Atom):
                            obj = statement.left
                            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

                        if not isinstance(iter_step.left, Atom):
                            obj = iter_step.left
                            raise TypeError(f"Expected Atom, but found {type(obj)}\n{obj}")

                        result = None
                        cur_iter = iter_start
                        while self.__compare(statement.left, cur_iter, statement.right):
                            init_iter = Pair(
                                Atom("var"), Pair(iter_name, Pair(Atom("float"), cur_iter))
                            )
                            cur_body = Pair(body.left, Pair(init_iter, body.right))

                            result = self.run(cur_body)

                            if result is not None:
                                break

                            cur_iter = Atom(
                                str(Pair(iter_step.left, Pair(cur_iter, iter_step.right)).calc())
                            )

                        return result

                    case _:
                        # Calling a function if it exists
                        return self.__call_func(cmd, program.right)

        raise SyntaxError(f"Unknown structure (type: {type(program)}):\n{program}")
