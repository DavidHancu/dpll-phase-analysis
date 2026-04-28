import random

def generate_3sat(n_vars, n_clauses):
    clauses = []
    variables = list(range(1, n_vars + 1))
    for _ in range(n_clauses):
        # Pick 3 unique variables
        vars_sample = random.sample(variables, 3)
        # Randomly flip signs
        clause = [v if random.random() > 0.5 else -v for v in vars_sample]
        clauses.append(clause)
    return clauses