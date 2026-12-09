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

def test_jarra_capacidad_cero():
    with pytest.raises(ValueError):
        jarra = Jarra(0)