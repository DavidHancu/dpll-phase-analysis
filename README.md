# DPLL Phase Analysis

An exploration of the DPLL SAT solver and its behavior around the phase transition in random 3-SAT instances.

## About

This project implements the DPLL (Davis–Putnam–Logemann–Loveland) backtracking algorithm and examines phase transitions in SAT solving. It includes both a baseline implementation and a variant using the MOMS (Maximum Occurrences in Minimum-size clauses) heuristic for comparison.

## Documentation

- **[Grammar](./grammar.bnf)** — Formal grammar specification for the SAT instances
- **[Research Paper](./paper.pdf)** — Full analysis and findings

## Results

### Phase Transition

![Phase Transition Plot](plots/phase_transition.png)

### Heuristics Comparison

![Heuristics Comparison](plots/heuristics.png)

## Setup

Requires Python 3.13.2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the solver:

```bash
python main.py -n 20 -l 85
```

Options:
- `-n` — Number of variables (default: 20)
- `-l` — Number of clauses (default: 85)
- `--heuristic` — Use MOMS heuristic

Run tests:

```bash
pytest tests/
```

## Project Structure

- `src/solver.py` — DPLL solver implementation
- `src/generator.py` — Random 3-SAT instance generator
- `src/parser.py` — Parsing utilities
- `analysis.ipynb` — Analysis and experimental results
