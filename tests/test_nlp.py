import pytest
from hypothesis import given, strategies as st
from src.optimizer import propose_optimizations

def test_optimization_logic():
    # Prueba unitaria simple
    sample_issues = {"Suba": 10}
    result = propose_optimizations(sample_issues, threshold=5)
    assert "INCREMENTO DE FLOTA" in result[0]

@given(st.dictionaries(st.text(min_size=1), st.integers(min_value=0, max_value=100)))
def test_optimizer_robustness(random_issues):
    # Prueba de propiedad con Hypothesis
    result = propose_optimizations(random_issues)
    assert isinstance(result, list)
    assert len(result) == len(random_issues)