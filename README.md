# Digital Boolean Simplifier

Minimize small Boolean functions supplied as minterm indices using prime implicants and exact cover search.

## Objective
Practice Boolean algebra reduction and verify minimized covers against truth tables.

## Technologies Used
Python 3.10+ standard library.

## Requirements
Python 3.10+; supports one to four variables and non-empty on-sets.

## Working Principle
Quine–McCluskey combining derives prime implicants. Exact subset search selects a cover minimizing term count, then literal count. Ties are deterministic. Don't-care terms are not supported.

## Implementation
`src/simplify.py` returns bit patterns where `-` denotes an eliminated variable.

## Execution Instructions
`python src/simplify.py`; tests: `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: outputs are symbolic implicants, not a physical or HDL circuit.

## Results and Output
Minterms `[1,3,5,7]` for three variables reduce to `--1`, equivalent to the least significant input.

## Applications
Truth-table minimization and digital logic study.

## Future Improvements
Support don't-care sets and emit named-variable expressions.
