"""Algoritmos propios para ordenar nodos de la bitácora."""


def _partir(cabeza):
    lento = cabeza
    rapido = cabeza.siguiente
    while rapido is not None and rapido.siguiente is not None:
        lento = lento.siguiente
        rapido = rapido.siguiente.siguiente
    mitad = lento.siguiente
    lento.siguiente = None
    return cabeza, mitad


def _mezclar(izquierda, derecha, criterio):
    inicio = None
    cola = None
    while izquierda is not None and derecha is not None:
        if getattr(izquierda.dato, criterio) <= getattr(derecha.dato, criterio):
            elegido = izquierda
            izquierda = izquierda.siguiente
        else:
            elegido = derecha
            derecha = derecha.siguiente
        if inicio is None:
            inicio = cola = elegido
        else:
            cola.siguiente = elegido
            cola = elegido
    resto = izquierda if izquierda is not None else derecha
    if inicio is None:
        return resto
    cola.siguiente = resto
    return inicio


def _merge_sort(cabeza, criterio):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza
    izquierda, derecha = _partir(cabeza)
    izquierda = _merge_sort(izquierda, criterio)
    derecha = _merge_sort(derecha, criterio)
    return _mezclar(izquierda, derecha, criterio)


def ordenar_por_monto(lista_simple):
    """Mergesort enlazado ascendente por monto; trabaja sobre los nodos."""
    lista_simple.cabeza = _merge_sort(lista_simple.cabeza, "monto")
    actual = lista_simple.cabeza
    lista_simple.cola = None
    while actual is not None:
        lista_simple.cola = actual
        actual = actual.siguiente
