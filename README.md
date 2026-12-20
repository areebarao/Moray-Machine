# Pushdown Automaton (PDA): Arithmetic Expression Validator

**Course:** Theory of Automata  
**Topic:** Pushdown Automata (PDA) — Simple Arithmetic Expression Validator  

---

## 1. Project Overview
A Deterministic Pushdown Automaton (DPDA) that validates whether a given arithmetic expression has:
- Properly balanced parentheses `(` and `)`
- Valid placement of operands (`0-9`, `a-z`, `A-Z`) and binary operators (`+`, `-`, `*`, `/`)

---

## 2. Formal Definition
A PDA is defined as a 7-tuple:
$$M = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$$

- **$Q$ (States):** $\{q_0, q_1, q_f\}$
  - $q_0$: Expecting an operand or `(`
  - $q_1$: Expecting an operator or `)`
  - $q_f$: Accepting state (when input ends in $q_1$ and stack top is $Z_0$)
- **$\Sigma$ (Input Alphabet):** $\{a\text{-}z, A\text{-}Z, 0\text{-}9, +, -, *, /, (, )\}$
- **$\Gamma$ (Stack Alphabet):** $\{Z_0, (\}$
- **$q_0$ (Start State):** $q_0$
- **$Z_0$ (Initial Stack Symbol):** $Z_0$
- **$F$ (Accepting States):** $\{q_f\}$

---

## 3. Transition Rules ($\delta$)
Format: $\delta(\text{current state}, \text{input}, \text{stack top}) \rightarrow (\text{next state}, \text{stack action})$

1. $\delta(q_0, \text{'('}, X) \rightarrow (q_0, \text{'('}X)$ — *Push `(` onto stack*
2. $\delta(q_0, \text{operand}, X) \rightarrow (q_1, X)$ — *Move to $q_1$*
3. $\delta(q_1, \text{operator}, X) \rightarrow (q_0, X)$ — *Move back to $q_0$*
4. $\delta(q_1, \text{')'}, \text{'('}) \rightarrow (q_1, \varepsilon)$ — *Pop matching `(`*
5. $\delta(q_1, \varepsilon, Z_0) \rightarrow (q_f, Z_0)$ — *Accept if input ends and stack is empty ($Z_0$)*

---

## 4. How to Run
```bash
python pda_validator.py
```

### Sample Output
- `(a+b)*c` -> **ACCEPTED**
- `((2+3)*4)-5` -> **ACCEPTED**
- `(a+b` -> **REJECTED**
- `a++b` -> **REJECTED**
