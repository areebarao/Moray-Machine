"""
Pushdown Automaton (PDA) - Arithmetic Expression Validator GUI App
Built with Python's built-in tkinter (no extra installation required).
"""

import tkinter as tk
from tkinter import ttk


class ArithmeticPDAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDA Arithmetic Expression Validator")
        self.root.geometry("760x540")
        self.root.configure(bg="#1e1e2e")

        self._build_ui()

    def _build_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="Pushdown Automaton (PDA) — Expression Validator",
            font=("Segoe UI", 16, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        )
        title.pack(pady=(16, 4))

        subtitle = tk.Label(
            self.root,
            text="Validates operands (a-z, 0-9), operators (+, -, *, /), and parentheses ( )",
            font=("Segoe UI", 10),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        subtitle.pack(pady=(0, 12))

        # Input Frame
        input_frame = tk.Frame(self.root, bg="#1e1e2e")
        input_frame.pack(fill="x", padx=24, pady=6)

        self.expr_var = tk.StringVar(value="(a+b)*c")
        self.entry = tk.Entry(
            input_frame,
            textvariable=self.expr_var,
            font=("Consolas", 13),
            bg="#313244",
            fg="#cdd6f4",
            insertbackground="#cdd6f4",
            relief="flat",
            bd=8,
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry.bind("<Return>", lambda e: self.run_validation())

        validate_btn = tk.Button(
            input_frame,
            text="Validate",
            command=self.run_validation,
            font=("Segoe UI", 11, "bold"),
            bg="#89b4fa",
            fg="#1e1e2e",
            activebackground="#74c7ec",
            relief="flat",
            padx=18,
            pady=8,
            cursor="hand2",
        )
        validate_btn.pack(side="right")

        # Quick Test Presets
        preset_frame = tk.Frame(self.root, bg="#1e1e2e")
        preset_frame.pack(fill="x", padx=24, pady=(4, 10))

        tk.Label(
            preset_frame,
            text="Quick Test:",
            font=("Segoe UI", 9),
            bg="#1e1e2e",
            fg="#a6adc8",
        ).pack(side="left", padx=(0, 8))

        for sample in ["(a+b)*c", "((2+3)*4)-5", "a*B", "(a+b", "a++b", "a+b)"]:
            btn = tk.Button(
                preset_frame,
                text=sample,
                command=lambda s=sample: self.set_and_run(s),
                font=("Consolas", 9),
                bg="#313244",
                fg="#cdd6f4",
                activebackground="#45475a",
                relief="flat",
                padx=8,
                pady=3,
                cursor="hand2",
            )
            btn.pack(side="left", padx=3)

        # Result Banner
        self.result_label = tk.Label(
            self.root,
            text="Enter an expression and click Validate",
            font=("Segoe UI", 12, "bold"),
            bg="#313244",
            fg="#cdd6f4",
            pady=10,
        )
        self.result_label.pack(fill="x", padx=24, pady=(4, 10))

        # Trace Table
        table_frame = tk.Frame(self.root, bg="#1e1e2e")
        table_frame.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#181825",
            foreground="#cdd6f4",
            fieldbackground="#181825",
            rowheight=26,
            font=("Consolas", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#313244",
            foreground="#cdd6f4",
            font=("Segoe UI", 10, "bold"),
        )

        columns = ("step", "state", "input", "action", "stack")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("step", text="Step")
        self.tree.heading("state", text="State")
        self.tree.heading("input", text="Input")
        self.tree.heading("action", text="Action")
        self.tree.heading("stack", text="Stack")

        self.tree.column("step", width=55, anchor="center")
        self.tree.column("state", width=70, anchor="center")
        self.tree.column("input", width=70, anchor="center")
        self.tree.column("action", width=280, anchor="w")
        self.tree.column("stack", width=180, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def set_and_run(self, sample):
        self.expr_var.set(sample)
        self.run_validation()

    def run_validation(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        expr = self.expr_var.get().replace(" ", "")
        if not expr:
            self.result_label.config(text="REJECTED — Empty expression", bg="#f38ba8", fg="#1e1e2e")
            return

        stack = ["Z0"]
        state = "q0"

        for step, ch in enumerate(expr, start=1):
            if state == "q0":
                if ch == "(":
                    stack.append("(")
                    action = "PUSH '('"
                elif ch.isalnum():
                    state = "q1"
                    action = f"Read operand '{ch}' -> q1"
                else:
                    self.tree.insert("", "end", values=(step, state, ch, "ERROR: expected operand or '('", str(stack)))
                    self.result_label.config(text="REJECTED — Invalid syntax", bg="#f38ba8", fg="#1e1e2e")
                    return
            elif state == "q1":
                if ch in "+-*/":
                    state = "q0"
                    action = f"Read operator '{ch}' -> q0"
                elif ch == ")":
                    if stack[-1] == "(":
                        stack.pop()
                        action = "POP '('"
                    else:
                        self.tree.insert("", "end", values=(step, state, ch, "ERROR: unmatched ')'", str(stack)))
                        self.result_label.config(text="REJECTED — Unmatched ')'", bg="#f38ba8", fg="#1e1e2e")
                        return
                else:
                    self.tree.insert("", "end", values=(step, state, ch, "ERROR: expected operator or ')'", str(stack)))
                    self.result_label.config(text="REJECTED — Invalid syntax", bg="#f38ba8", fg="#1e1e2e")
                    return

            self.tree.insert("", "end", values=(step, state, ch, action, str(stack)))

        if state == "q1" and stack == ["Z0"]:
            self.result_label.config(text="ACCEPTED — Valid Arithmetic Expression", bg="#a6e3a1", fg="#1e1e2e")
        else:
            self.result_label.config(text="REJECTED — Incomplete or unclosed '('", bg="#f38ba8", fg="#1e1e2e")


if __name__ == "__main__":
    root = tk.Tk()
    app = ArithmeticPDAApp(root)
    root.mainloop()
