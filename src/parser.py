import re

class ExpressionBuilder:
    def __init__(self):
        self.var_map = {}  # Maps string names like "A" to integers
        self.next_id = 1

    def parse(self, expression: str):
        """
        Input: "(A | B | ~C) & (~A | C)"
        Output: [[1, 2, -3], [-1, 3]]
        """
        # Split by '&' to get individual clauses
        str_clauses = expression.replace('(', '').replace(')', '').split('&')
        
        cnf = []
        for sc in str_clauses:
            clause = []
            # Split by '|' to get literals
            literals = sc.split('|')
            for lit in literals:
                lit = lit.strip()
                is_negated = lit.startswith('~')
                var_name = lit.replace('~', '').strip()
                
                if var_name not in self.var_map:
                    self.var_map[var_name] = self.next_id
                    self.next_id += 1
                
                var_id = self.var_map[var_name]
                clause.append(-var_id if is_negated else var_id)
            cnf.append(clause)
        return cnf

    def get_assignment_map(self, result_dict):
        """Converts {1: True} back to {'A': True}"""
        return {name: result_dict.get(idx, None) for name, idx in self.var_map.items()}