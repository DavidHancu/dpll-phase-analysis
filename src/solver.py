class DPLLSolver:
    def __init__(self):
        self.backtracks = 0

    def _get_heuristic_var(self, clauses, assignment):
        """MOMS Heuristic: Pick variable that appears most in smallest clauses."""
        # Get all variables currently in the remaining clauses
        unassigned = self._get_unassigned_vars(clauses, assignment)
        
        # Find the minimum clause length
        min_len = min(len(c) for c in clauses)
        
        # Count occurrences of variables in clauses of that minimum length
        counts = {var: 0 for var in unassigned}
        for clause in clauses:
            if len(clause) == min_len:
                for lit in clause:
                    counts[abs(lit)] += 1
        
        # Return the variable with the highest count
        if not counts:
            return unassigned[0]
        return max(counts, key=lambda var: counts[var])

    def _pure_literal_elimination(self, clauses, assignment):
        """Assigns variables that only appear with one polarity."""
        changed = True
        while changed:
            changed = False
            # Flatten all literals currently in the formula
            literals = [lit for clause in clauses for lit in clause]
            unique_lits = set(literals)
            
            for lit in unique_lits:
                # If the negation is NOT present, it's a pure literal
                if -lit not in unique_lits:
                    var, val = (abs(lit), True) if lit > 0 else (abs(lit), False)
                    if var not in assignment:
                        assignment[var] = val
                        clauses = self._simplify(clauses, var, val)
                        changed = True
                        if clauses is False: return False, assignment
        return clauses, assignment

    def solve(self, clauses, assignment=None, use_heuristic=False):
        if assignment is None:
            assignment = {}
            self.backtracks = 0

        # 1. Simplify: Unit Propagation
        clauses, assignment = self._unit_propagation(clauses, assignment)
        if clauses is False: return False 
        
        # 2. Simplify: Pure Literal Elimination
        clauses, assignment = self._pure_literal_elimination(clauses, assignment)
        if clauses is False: return False
        
        if not clauses: return True # Satisfied!

        self.backtracks += 1

        # 3. Choose Variable (Naive vs Heuristic)
        if use_heuristic:
            var = self._get_heuristic_var(clauses, assignment)
        else:
            # Naive: Just pick the first available literal from the first clause
            var = abs(clauses[0][0])

        # 4. Recursive Branching
        # Try True
        if self.solve(self._simplify(clauses, var, True), {**assignment, var: True}, use_heuristic):
            return True
        # Try False
        return self.solve(self._simplify(clauses, var, False), {**assignment, var: False}, use_heuristic)

    def _unit_propagation(self, clauses, assignment):
        """Repeatedly reduce clauses with only one literal."""
        changed = True
        while changed:
            changed = False
            units = [c[0] for c in clauses if len(c) == 1]
            for unit in units:
                var, val = (abs(unit), True) if unit > 0 else (abs(unit), False)
                if var in assignment and assignment[var] != val:
                    return False, assignment # Conflict
                assignment[var] = val
                clauses = self._simplify(clauses, var, val)
                changed = True
                if clauses is False: return False, assignment
        return clauses, assignment

    def _simplify(self, clauses, var, val):
        """Removes satisfied clauses and prunes literals from unsatisfied ones."""
        new_clauses = []
        for clause in clauses:
            # If literal matches our assignment, the whole clause is satisfied
            if (var in clause and val) or (-var in clause and not val):
                continue
            # If the opposite literal is in the clause, remove it (it's useless now)
            new_clause = [l for l in clause if l != (var if not val else -var)]
            if not new_clause: return False # Empty clause = False
            new_clauses.append(new_clause)
        return new_clauses

    def _get_unassigned_vars(self, clauses, assignment):
        vars_in_clauses = set(abs(lit) for c in clauses for lit in c)
        return [v for v in vars_in_clauses if v not in assignment]