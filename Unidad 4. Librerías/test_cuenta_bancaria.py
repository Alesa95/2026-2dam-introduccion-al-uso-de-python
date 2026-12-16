import pytest
from libreria import CuentaBancaria

# Esto solo se usa en el ultimo test, para quien quiera ampliar
@pytest.fixture
def cuenta_con_saldo_inicial_1000():
    return CuentaBancaria("Pitufo",1000.0)

@pytest.mark.parametrize("titular, saldo, excepcion, mensaje", [
    (False,1000.0,TypeError,"El titular debe ser un string"),
    ("Pitufo",1,TypeError,"El saldo debe ser un float"),
    ("Pitufo",-1.0,ValueError,"El saldo debe ser igual o superior a cero")
])
def test_constructor_cuenta_bancaria_error(titular, saldo, excepcion, mensaje):
    with pytest.raises(excepcion, match=mensaje):
        CuentaBancaria(titular, saldo)

def test_constructor_cuenta_bancaria_normal():
    cuenta = CuentaBancaria("Pitufo",1000.0)
    assert cuenta.saldo == 1000.0

def test_constructor_cuenta_bancaria_defecto():
    cuenta = CuentaBancaria("Pitufo")
    assert cuenta.saldo == 0.0

@pytest.mark.parametrize("titular, saldo_inicial, cantidad_depositada, saldo_final", [
    ("Pitufo",1000.0,500.0,1500.0),
    ("Pitufo",0.0,100.0,100.0),
    ("Pitufo",0.0,0.0,0.0)
])
def test_depositar(titular, saldo_inicial, cantidad_depositada, saldo_final):
    cuenta = CuentaBancaria(titular, saldo_inicial)
    cuenta.depositar(cantidad_depositada)
    assert cuenta.saldo == saldo_final

@pytest.mark.parametrize("titular, saldo_inicial, cantidad_retirada, excepcion, mensaje", [
    ("Pitufo",1000.0,1000.1,ValueError,"La cantidad no puede ser superior al saldo"),
    ("Pitufo",1000.0,-1.0,ValueError,"La cantidad debe ser igual o superior a cero")
])
def test_retirar_error(titular, saldo_inicial, cantidad_retirada, excepcion, mensaje):
    cuenta = CuentaBancaria(titular, saldo_inicial)
    with pytest.raises(excepcion, match=mensaje):
        cuenta.retirar(cantidad_retirada)

# Este ejemplo usa las fixtures, para quien quiera ampliar
@pytest.mark.parametrize("cantidad_retirada, saldo_final", [
    (500.0,500.0),
    (1000.0,0.0)
])
def test_retirar(cuenta_con_saldo_inicial_1000 ,cantidad_retirada, saldo_final):
    cuenta_con_saldo_inicial_1000.retirar(cantidad_retirada)
    assert cuenta_con_saldo_inicial_1000.saldo == saldo_final