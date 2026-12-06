"""Nodos utilizados por las estructuras enlazadas del sistema."""


class NodoSimple:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class NodoDoble:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None
