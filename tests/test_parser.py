import pytest
from src.parser import ExpressionBuilder

def test_parser_to_cnf():
    """Verify the parser correctly maps strings to DIMACS-style integers."""
    builder = ExpressionBuilder()
    cnf = builder.parse("(A | ~B) & (B)")
    # A=1, B=2 -> [[1, -2], [2]]
    assert cnf == [[1, -2], [2]]
