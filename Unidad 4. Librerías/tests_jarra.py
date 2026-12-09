from libreria import Jarra
import pytest

def test_constructor_jarra_vacia():
    # 1. Preparar
    contenido_esperado = 0
    # 2. Actuar
    jarra = Jarra(1000)
    contenido_real = jarra.contenido
    # 3. Comprobar
    assert contenido_real == contenido_esperado

def test_constructor_jarra_contenido_superior_a_capacidad():
    jarra = Jarra(1000,1500)
    contenido_real = jarra.contenido
    contenido_esperado = 1000
    assert contenido_real == contenido_esperado

def test_constructor_jarra_capacidad_cero():
    with pytest.raises(ValueError):
        jarra = Jarra(0)

"""
Aqui lo ideal seria probar siempre tres jarras: una llena, 
una vacia, y otra a la mitad
"""

@pytest.mark.parametrize("capacidad, contenido_inicial, contenido_final", [
    (500,0,500),
    (1000,500,1000),
    (1500,1500,1500)
])
def test_llenar_jarra(capacidad, contenido_inicial, contenido_final):
    jarra = Jarra(capacidad, contenido_inicial)
    jarra.llenar()
    assert jarra.contenido == contenido_final

@pytest.mark.parametrize("capacidad, contenido_inicial, cantidad_servida, contenido_final", [
    (500,500,300,200),
    (500,300,200,100),
    (1000,500,500,0),
    (1000,0,0,0)
])
def test_servir(capacidad, contenido_inicial, cantidad_servida, contenido_final):
    jarra = Jarra(capacidad, contenido_inicial)
    jarra.servir(cantidad_servida)
    assert jarra.contenido == contenido_final

def test_servir_error():
    jarra = Jarra(500,500)
    with pytest.raises(ValueError):
        jarra.servir(501)