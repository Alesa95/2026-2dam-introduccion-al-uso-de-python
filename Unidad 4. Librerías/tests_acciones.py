import pytest
from libreria import convertir_acciones

@pytest.mark.parametrize("compania, acciones, moneda, resultado_esperado", [
    ("NVDA",10,"euro",1562.0),
    ("nvDA",10,"euro",1562.0),
    ("SONY",5,"dolar",132.88),
    ("sONY",5,"dolar",132.88),
    ("BMW",20,"libra",964.79),
    ("bmw",20,"libra",964.79)
])
def test_convertir_acciones(compania, acciones, moneda, resultado_esperado):
    resultado_obtenido = convertir_acciones(compania, acciones, moneda)
    assert resultado_obtenido == resultado_esperado

@pytest.mark.parametrize("compania, acciones, moneda, excepcion, mensaje", [
    (1,10,"euro",TypeError,"La compania debe ser un string"),
    ("NVDA",True,"euro",TypeError,"Las acciones deben ser un entero"),
    ("NVDA",10,5,TypeError,"La moneda debe ser un string"),
    ("patata",10,"euro",ValueError,"Compañia no valida"),
    ("NVDA",10,"yen",ValueError,"Moneda no valida")
])
def test_error_convertir_acciones(compania, acciones, moneda, excepcion, mensaje):
    with pytest.raises(excepcion, match=mensaje):
        convertir_acciones(compania, acciones, moneda)