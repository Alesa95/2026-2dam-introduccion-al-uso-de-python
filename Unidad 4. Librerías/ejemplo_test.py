import pytest
from libreria import *

# Casos que debemos comprobar:
# - Caso "feliz" = cuando la función funciona según lo esperado, un caso normal
# - Casos límite = cuando la función funciona pero está al borde de fallar
# - Errores = que se lanzan los errores adecuados

def test_sumatorio_de_0():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(0)
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_de_3():
    # 1. Preparación
    entrada = 3
    resultado_esperado = 6
    # 2. Acción
    resultado_obtenido = sumatorio(entrada)
    # 3. Validación
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_error_menor_que_cero():
    with pytest.raises(ValueError):
        sumatorio(-1)

def test_sumatorio_error_tipo():
    with pytest.raises(TypeError):
        sumatorio("hola")