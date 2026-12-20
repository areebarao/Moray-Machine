"""
Pushdown Automaton (PDA) - Arithmetic Expression Validator
Theory of Automata Project

Validates simple arithmetic expressions with:
- Operands: digits (0-9) or single-letter variables (a-z, A-Z)
- Operators: +, -, *, /
- Parentheses: (, )
"""


class ArithmeticPDA:
    def __init__(self):
        self.stack = ["Z0"]  # Z0 is the bottom-of-stack marker
        self.state = "q0"   # q0: expecting operand or '(', q1: expecting operator or ')'

    def reset(self):
        self.stack = ["Z0"]
        self.state = "q0"

    @staticmethod
    def is_operand(ch):
        return ch.isalnum()

    @staticmethod
    def is_operator(ch):
        return ch in "+-*/"

    def validate(self, expression, trace=True):
        self.reset()
        expr = expression.replace(" ", "")

        if not expr:
            if trace:
                print("Empty expression -> REJECTED")
            return False

        if trace:
            print(f"\nValidating: {expression}")
            print(f"{'Step':<5} {'State':<7} {'Input':<7} {'Action':<22} {'Stack'}")
            print("-" * 60)

        for step, ch in enumerate(expr, start=1):
            action = ""

            if self.state == "q0":
                if ch == "(":
                    self.stack.append("(")
                    action = "PUSH '('"
                elif self.is_operand(ch):
                    self.state = "q1"
                    action = f"Read operand '{ch}' -> q1"
                else:
                    if trace:
                        print(f"{step:<5} {self.state:<7} {ch:<7} {'ERROR (expected operand/()':<22} {self.stack}")
                    return False

            elif self.state == "q1":
                if self.is_operator(ch):
                    self.state = "q0"
                    action = f"Read operator '{ch}' -> q0"
                elif ch == ")":
                    if self.stack[-1] == "(":
                        self.stack.pop()
                        action = "POP '('"
                    else:
                        if trace:
                            print(f"{step:<5} {self.state:<7} {ch:<7} {'ERROR (unmatched ))':<22} {self.stack}")
                        return False
                else:
                    if trace:
                        print(f"{step:<5} {self.state:<7} {ch:<7} {'ERROR (expected op/())':<22} {self.stack}")
                    return False

            if trace:
                print(f"{step:<5} {self.state:<7} {ch:<7} {action:<22} {self.stack}")

        # Accept if we end in q1 (last token was operand or ')') and stack only has Z0
        accepted = (self.state == "q1") and (self.stack == ["Z0"])
        if trace:
            print("-" * 60)
            print("Result:", "ACCEPTED" if accepted else "REJECTED (incomplete or unclosed '(')")
        return accepted


if __name__ == "__main__":
    pda = ArithmeticPDA()

    test_cases = [
        "(a+b)*c",
        "((2+3)*4)-5",
        "a+(b*c)/d",
        "(a+b",
        "a++b",
        "()a+b",
        "a+b)",
    ]

    for expr in test_cases:
        pda.validate(expr, trace=True)

    print("\n--- Interactive Mode (type 'exit' to quit) ---")
    while True:
        user_expr = input("\nEnter expression: ").strip()
        if user_expr.lower() == "exit":
            break
        pda.validate(user_expr, trace=True)
