NVDA = 156.20
SONY = 24.16
BMW = 58.12
EURO_DOLAR = 1.1
EURO_LIBRA = 0.83

def convertir_acciones(compania, acciones, moneda):
    if not isinstance(compania, str):
        raise TypeError("La compania debe ser un string")
    if not isinstance(acciones, int) or isinstance(acciones, bool):
        raise TypeError("Las acciones deben ser un entero")
    if not isinstance(moneda, str):
        raise TypeError("La moneda debe ser un string")

    moneda = moneda.upper()
    compania = compania.upper()
    resultado = 0

    if compania == "NVDA":
        resultado = acciones * NVDA
    elif compania == "SONY":
        resultado = acciones * SONY
    elif compania == "BMW":
        resultado = acciones * BMW
    else:
        raise ValueError("Compañia no valida")

    if moneda == "EURO":
        pass
    elif moneda == "DOLAR":
        resultado = resultado * EURO_DOLAR
    elif moneda == "LIBRA":
        resultado = resultado * EURO_LIBRA
    else:
        raise ValueError("Moneda no valida")

    return round(resultado,2)

def sumatorio(n : int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Solo se aceptan enteros")
    if n < 0:
        raise ValueError("El número debe ser igual o superior a cero")
    sumatorio = 0
    for i in range(1,n+1):
        sumatorio += i
    return sumatorio

def factorial(n : int) -> int:
    factorial = 1
    for i in range(1,n+1):
        factorial *= i
    return factorial

class Jarra:
    def __init__ (self, capacidad, contenido = 0):
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser superior a 0")
        if contenido < 0:
            raise ValueError("El contenido debe ser igual o superior a 0")
        self.capacidad = capacidad
        self.contenido = contenido
        if self.contenido > self.capacidad:
            self.contenido = self.capacidad

    def llenar (self):
        self.contenido = self.capacidad

    def vaciar (self):
        self.contenido = 0

    def servir (self, cantidad):
        if cantidad > self.contenido:
            raise ValueError("La jarra no tiene suficiente cantidad")
        self.contenido -= cantidad

    def llenar_desde (self, jarra : Jarra):
        if jarra.contenido <= (self.capacidad - self.contenido):
            self.contenido += jarra.contenido
            jarra.vaciar()
        elif jarra.contenido > (self.capacidad - self.contenido):
            jarra.contenido -= (self.capacidad - self.contenido)
            self.llenar()

    def __str__ (self):
        return f"Capacidad: {self.capacidad} | Contenido: {self.contenido}"

class CuentaBancaria:
    def __init__ (self, titular, saldo = 0.0):
        if not isinstance(titular, str):
            raise TypeError("El titular debe ser un string")
        if not isinstance(saldo, float):
            raise TypeError("El saldo debe ser un float")
        if saldo < 0:
            raise ValueError("El saldo debe ser igual o superior a cero")
        self.titular = titular
        self.saldo = saldo

    def depositar (self, cantidad):
        if cantidad < 0:
            raise ValueError("La cantidad debe ser igual o superior a cero")
        self.saldo += cantidad

    def retirar (self, cantidad):
        if cantidad < 0:
            raise ValueError("La cantidad debe ser igual o superior a cero")
        elif cantidad > self.saldo:
            raise ValueError("La cantidad no puede ser superior al saldo")
        self.saldo -= cantidad

    def __str__ (self):
        return f"Cuenta de {self.titular} | Saldo = {self.saldo}"