"""Implementaciones propias de las estructuras solicitadas en la consigna."""

from nodos import NodoSimple, NodoDoble


class MatrizCajas:
    """La matriz es la única estructura que utiliza arreglos de Python."""
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.celdas = [[None for _ in range(columnas)] for _ in range(filas)]

    def asignar_disponible(self, cliente):
        for fila in range(self.filas):
            for columna in range(self.columnas):
                if self.celdas[fila][columna] is None:
                    self.celdas[fila][columna] = cliente
                    return fila, columna
        return None

    def liberar(self, fila, columna):
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            raise IndexError("La caja indicada no existe.")
        cliente = self.celdas[fila][columna]
        self.celdas[fila][columna] = None
        return cliente

    def mostrar(self):
        print("\nEstado de cajas (L = libre, O = ocupada):")
        for fila in range(self.filas):
            texto = "  ".join("L" if self.celdas[fila][columna] is None else "O"
                              for columna in range(self.columnas))
            print(f"  Fila {fila + 1}: {texto}")


class ListaSimple:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def insertar_inicio(self, dato):
        nodo = NodoSimple(dato)
        nodo.siguiente = self.cabeza
        self.cabeza = nodo
        if self.cola is None:
            self.cola = nodo
        self.tamano += 1

    def insertar_final(self, dato):
        nodo = NodoSimple(dato)
        if self.cola is None:
            self.cabeza = self.cola = nodo
        else:
            self.cola.siguiente = nodo
            self.cola = nodo
        self.tamano += 1

    def buscar(self, clave, atributo="identificador"):
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, atributo, None) == clave:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar(self, clave, atributo="identificador"):
        anterior = None
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, atributo, None) == clave:
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                if self.cola is actual:
                    self.cola = anterior
                actual.siguiente = None
                self.tamano -= 1
                return actual.dato
            anterior, actual = actual, actual.siguiente
        return None

    def mostrar(self):
        if self.cabeza is None:
            print("  (sin registros)")
            return
        actual = self.cabeza
        while actual is not None:
            print(f"  {actual.dato}")
            actual = actual.siguiente

    def ordenar_burbuja(self, criterio):
        """Ordena los datos por intercambio, sin convertirlos a una lista."""
        if criterio not in ("identificador", "monto"):
            raise ValueError("Criterio de ordenamiento no válido.")
        limite = self.tamano
        while limite > 1:
            actual = self.cabeza
            hubo_cambio = False
            indice = 1
            while actual is not None and actual.siguiente is not None and indice < limite:
                izquierda = getattr(actual.dato, criterio)
                derecha = getattr(actual.siguiente.dato, criterio)
                if izquierda > derecha:
                    actual.dato, actual.siguiente.dato = actual.siguiente.dato, actual.dato
                    hubo_cambio = True
                actual = actual.siguiente
                indice += 1
            if not hubo_cambio:
                break
            limite -= 1


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def insertar_final(self, dato):
        nodo = NodoDoble(dato)
        if self.cola is None:
            self.cabeza = self.cola = nodo
        else:
            nodo.anterior = self.cola
            self.cola.siguiente = nodo
            self.cola = nodo
        self.tamano += 1

    def buscar(self, clave, atributo="identificador"):
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, atributo, None) == clave:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar(self, clave, atributo="identificador"):
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, atributo, None) == clave:
                if actual.anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    actual.anterior.siguiente = actual.siguiente
                if actual.siguiente is None:
                    self.cola = actual.anterior
                else:
                    actual.siguiente.anterior = actual.anterior
                actual.anterior = actual.siguiente = None
                self.tamano -= 1
                return actual.dato
            actual = actual.siguiente
        return None

    def mostrar_adelante(self):
        actual = self.cabeza
        if actual is None:
            print("  (sin créditos activos)")
            return
        while actual is not None:
            print(f"  {actual.dato}")
            actual = actual.siguiente

    def mostrar_atras(self):
        actual = self.cola
        if actual is None:
            print("  (sin créditos activos)")
            return
        while actual is not None:
            print(f"  {actual.dato}")
            actual = actual.anterior


class ListaCircular:
    def __init__(self):
        self.ultimo = None
        self.actual = None
        self.tamano = 0

    def insertar_final(self, dato):
        nodo = NodoSimple(dato)
        if self.ultimo is None:
            nodo.siguiente = nodo
            self.ultimo = self.actual = nodo
        else:
            nodo.siguiente = self.ultimo.siguiente
            self.ultimo.siguiente = nodo
            self.ultimo = nodo
        self.tamano += 1

    def siguiente_turno(self):
        if self.actual is None:
            return None
        asignado = self.actual.dato
        self.actual = self.actual.siguiente
        return asignado

    def mostrar(self):
        if self.ultimo is None:
            print("  (sin asesores)")
            return
        primero = self.ultimo.siguiente
        actual = primero
        while True:
            marca = " <- próximo" if actual is self.actual else ""
            print(f"  {actual.dato}{marca}")
            actual = actual.siguiente
            if actual is primero:
                break


class Cola:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def enqueue(self, dato):
        nodo = NodoSimple(dato)
        if self.final is None:
            self.frente = self.final = nodo
        else:
            self.final.siguiente = nodo
            self.final = nodo
        self.tamano += 1

    def dequeue(self):
        if self.frente is None:
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato

    def peek(self):
        return None if self.frente is None else self.frente.dato

    def is_empty(self):
        return self.frente is None

    def mostrar(self):
        if self.is_empty():
            print("  (cola vacía)")
            return
        actual = self.frente
        while actual is not None:
            print(f"  {actual.dato}")
            actual = actual.siguiente


class Pila:
    def __init__(self):
        self.tope = None
        self.tamano = 0

    def push(self, dato):
        nodo = NodoSimple(dato)
        nodo.siguiente = self.tope
        self.tope = nodo
        self.tamano += 1

    def pop(self):
        if self.tope is None:
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamano -= 1
        return dato

    def peek(self):
        return None if self.tope is None else self.tope.dato

    def is_empty(self):
        return self.tope is None

    def mostrar(self):
        if self.is_empty():
            print("  (pila vacía)")
            return
        actual = self.tope
        while actual is not None:
            print(f"  {actual.dato}")
            actual = actual.siguiente

