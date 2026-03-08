import pytest
from hypothesis import given, strategies as st
from src.analyzer import analyze_data
from src.optimizer import propose_optimizations

# --- PRUEBAS DE INTEGRACIÓN (PyTest) ---

def test_pipeline_flow():
    """
    Verifica que el flujo entre el análisis y la optimización funcione.
    """
    mock_data = ["Caos en el Portal Norte", "Retrasos en Portal Norte"]
    # El analizador debería detectar 'Portal Norte'
    incidencias = analyze_data(mock_data)
    assert "Portal Norte" in incidencias
    assert incidencias["Portal Norte"] == 2
    
    # El optimizador debería generar una propuesta
    propuestas = propose_optimizations(incidencias, threshold=2)
    assert any("INCREMENTO" in p for p in propuestas)

# --- PRUEBAS DE ROBUSTEZ (Hypothesis) ---

@given(st.lists(st.text(min_size=0, max_size=500)))
def test_analyzer_with_random_input(random_texts):
    """
    Usa Hypothesis para enviar strings aleatorios (emojis, nulos, 
    caracteres especiales) y asegurar que spaCy no falle.
    """
    try:
        resultado = analyze_data(random_texts)
        assert isinstance(resultado, dict)
    except Exception as e:
        pytest.fail(f"El analizador falló con entrada aleatoria: {e}")

@given(st.dictionaries(st.text(), st.integers(min_value=-100, max_value=1000)))
def test_optimizer_boundaries(random_dict):
    """
    Verifica que el optimizador maneje cualquier cantidad de reportes, 
    incluso números negativos o extremos.
    """
    propuestas = propose_optimizations(random_dict)
    assert isinstance(propuestas, list)
    assert len(propuestas) == len(random_dict)