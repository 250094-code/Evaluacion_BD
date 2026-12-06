# Sistema de atención de una sucursal bancaria

Aplicación interactiva de consola en Python para simular turnos, cajas,
asesores, créditos, remesas y transacciones bancarias ficticias.

## Ejecución

Desde esta carpeta, ejecuta:

```text
python main.py
```

El sistema inicia con diez clientes en la cola, además de créditos y remesas
precargados. Selecciona **2** para atender al siguiente cliente. Las solicitudes
de crédito atendidas se agregan a la lista de créditos activos; cada atención
terminada se incorpora a la bitácora.

## Archivos

- `modelos.py`: clientes, asesores, créditos, remesas y transacciones.
- `nodos.py`: nodos simple y doble.
- `estructuras.py`: matriz de cajas, listas, cola y pila implementadas a mano.
- `ordenamiento.py`: mergesort enlazado para la bitácora por monto.
- `main.py`: menú de consola, datos iniciales y conexión del flujo operativo.

La bitácora también se puede ordenar por ID con burbuja desde el menú. No se
utilizan `list.sort()` ni `sorted()`; la matriz de cajas es la única estructura
que almacena sus celdas en listas de Python.
