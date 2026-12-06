"""Modelos de datos de la sucursal bancaria."""


class Cliente:
    def __init__(self, identificador, nombre, operacion, monto):
        self.identificador = identificador
        self.nombre = nombre
        self.operacion = operacion
        self.monto = monto

    def __str__(self):
        return (f"Cliente {self.identificador}: {self.nombre} | "
                f"{self.operacion} | ${self.monto:.2f}")


class Asesor:
    def __init__(self, identificador, nombre):
        self.identificador = identificador
        self.nombre = nombre

    def __str__(self):
        return f"{self.identificador} - {self.nombre}"


class Credito:
    def __init__(self, identificador, cliente, monto, plazo_meses):
        self.identificador = identificador
        self.cliente = cliente
        self.monto = monto
        self.plazo_meses = plazo_meses

    def __str__(self):
        return (f"Crédito {self.identificador} | {self.cliente} | "
                f"${self.monto:.2f} | {self.plazo_meses} meses")


class Remesa:
    def __init__(self, identificador, descripcion, monto):
        self.identificador = identificador
        self.descripcion = descripcion
        self.monto = monto

    def __str__(self):
        return f"Remesa {self.identificador} | {self.descripcion} | ${self.monto:.2f}"


class Transaccion:
    def __init__(self, identificador, cliente, operacion, monto, caja, asesor):
        self.identificador = identificador
        self.cliente = cliente
        self.operacion = operacion
        self.monto = monto
        self.caja = caja
        self.asesor = asesor

    def __str__(self):
        return (f"Transacción {self.identificador} | {self.cliente} | "
                f"{self.operacion} | ${self.monto:.2f} | Caja {self.caja} | "
                f"Asesor {self.asesor}")
