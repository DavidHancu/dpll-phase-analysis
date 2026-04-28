import argparse
from src.solver import DPLLSolver
from src.generator import generate_3sat

def main():
    parser = argparse.ArgumentParser(description="DPLL SAT Solver Research Tool")
    parser.add_argument("-n", type=int, default=20, help="Number of variables")
    parser.add_argument("-l", type=int, default=85, help="Number of clauses")
    parser.add_argument("--heuristic", action="store_true", help="Use MOMS heuristic")
    
    args = parser.parse_args()
    
    clauses = generate_3sat(args.n, args.l)
    solver = DPLLSolver()
    result = solver.solve(clauses, use_heuristic=args.heuristic)
    
    print(f"Result: {'Satisfiable' if result else 'Unsatisfiable'}")
    print(f"Backtracks: {solver.backtracks}")

if __name__ == "__main__":
    main()