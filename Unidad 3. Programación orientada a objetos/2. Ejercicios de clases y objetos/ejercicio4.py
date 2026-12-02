class Tarjeta:
    def __init__(self, titular : str, saldo : float = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad : float):
        if cantidad > self.saldo:
            raise ValueError("Error")
        self.saldo -= cantidad

    def recibir_ingreso(self, cantidad : float):
        self.saldo += cantidad

class TarjetaCredito(Tarjeta):
    def __init__(self, titular, saldo = 0, deuda_acumulada = 0, limite_credito = 1000):
        super.__init__(titular, saldo)
        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad):
        if cantidad > self.limite_credito - self.deuda_acumulada:
            raise ValueError("Error")
        self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise ValueError("Error")
        self.saldo -= self.deuda_acumulada
        self.deuda_acumulada = 0