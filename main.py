"""Aplicación interactiva de consola para simular una sucursal bancaria."""

from estructuras import MatrizCajas, ListaSimple, ListaDoble, ListaCircular, Cola, Pila
from modelos import Cliente, Asesor, Credito, Remesa, Transaccion
from ordenamiento import ordenar_por_monto


def crear_sistema():
    cajas = MatrizCajas(2, 3)
    cola_clientes = Cola()
    creditos_activos = ListaDoble()
    bitacora = ListaSimple()
    asesores = ListaCircular()
    remesas = Pila()

    asesores.insertar_final(Asesor(1, "Susana Ruiz"))
    asesores.insertar_final(Asesor(2, "Luis Mora"))
    asesores.insertar_final(Asesor(3, "Sofía León"))

    # Diez turnos precargados para probar la atención sin capturar datos.
    cola_clientes.enqueue(Cliente(101, "María López", "Depósito", 1250.00))
    cola_clientes.enqueue(Cliente(102, "Carlos Díaz", "Retiro", 500.00))
    cola_clientes.enqueue(Cliente(103, "Elena Torres", "Solicitud de crédito", 12000.00))
    cola_clientes.enqueue(Cliente(104, "Jorge Pérez", "Depósito", 2300.00))
    cola_clientes.enqueue(Cliente(105, "Paula Cruz", "Retiro", 800.00))
    cola_clientes.enqueue(Cliente(106, "Diego Luna", "Solicitud de crédito", 18000.00))
    cola_clientes.enqueue(Cliente(107, "Nora Gil", "Depósito", 975.00))
    cola_clientes.enqueue(Cliente(108, "Iván Solís", "Retiro", 350.00))
    cola_clientes.enqueue(Cliente(109, "Marta Ríos", "Depósito", 4200.00))
    cola_clientes.enqueue(Cliente(110, "Raúl Vega", "Solicitud de crédito", 9000.00))

    creditos_activos.insertar_final(Credito(501, "Elena Torres", 12000.00, 24))
    creditos_activos.insertar_final(Credito(502, "Diego Luna", 18000.00, 36))
    creditos_activos.insertar_final(Credito(503, "Rosa Campos", 7000.00, 12))
    remesas.push(Remesa(701, "Efectivo de apertura", 25000.00))
    remesas.push(Remesa(702, "Reposición de cajero", 10000.00))
    remesas.push(Remesa(703, "Envío de valores", 15000.00))

    return cajas, cola_clientes, creditos_activos, bitacora, asesores, remesas


def leer_entero(mensaje, minimo=None):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo is not None and valor < minimo:
                print(f"Escribe un número igual o mayor que {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada no válida: escribe un número entero.")


def leer_monto(mensaje, permitir_cero=False):
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0 or (valor == 0 and not permitir_cero):
                print("El monto debe ser mayor que cero.")
                continue
            return valor
        except ValueError:
            print("Entrada no válida: escribe un monto numérico.")


def procesar_siguiente(cajas, cola, creditos, bitacora, asesores, contador_transaccion, contador_credito):
    if cola.is_empty():
        print("No hay clientes esperando.")
        return contador_transaccion, contador_credito

    cliente = cola.peek()
    ubicacion = cajas.asignar_disponible(cliente)
    if ubicacion is None:
        print("Todas las cajas están ocupadas. El cliente permanece en la cola.")
        return contador_transaccion, contador_credito

    cliente = cola.dequeue()
    asesor = asesores.siguiente_turno()
    fila, columna = ubicacion
    numero_caja = fila * cajas.columnas + columna + 1
    print(f"\nAtendiendo: {cliente}")
    print(f"Caja {numero_caja}; asesor {asesor.nombre}.")

    if cliente.operacion == "Solicitud de crédito":
        credito = Credito(contador_credito, cliente.nombre, cliente.monto, 24)
        creditos.insertar_final(credito)
        print(f"Solicitud registrada como crédito activo: {credito}")
        contador_credito += 1

    transaccion = Transaccion(contador_transaccion, cliente.nombre,
                              cliente.operacion, cliente.monto,
                              numero_caja, asesor.nombre)
    bitacora.insertar_final(transaccion)
    cajas.liberar(fila, columna)
    print("Atención finalizada; caja liberada y operación agregada a la bitácora.")
    return contador_transaccion + 1, contador_credito


def mostrar_menu():
    print("""
========== SUCURSAL BANCARIA ==========
1. Ver estado de cajas y cola
2. Atender siguiente cliente
3. Registrar cliente en la cola
4. Ver créditos activos (adelante y atrás)
5. Cerrar crédito por ID
6. Ver bitácora de transacciones
7. Ordenar bitácora por ID (burbuja)
8. Ordenar bitácora por monto (mergesort)
9. Ver asesores y próximo turno
10. Ver pila de remesas
11. Agregar remesa
12. Procesar remesa más reciente
0. Salir
=======================================
""")


def main():
    cajas, cola, creditos, bitacora, asesores, remesas = crear_sistema()
    siguiente_transaccion = 1001
    siguiente_credito = 504
    siguiente_cliente = 111
    siguiente_remesa = 704
    print("Sistema de simulación iniciado con 10 clientes precargados.")

    while True:
        mostrar_menu()
        opcion = leer_entero("Elige una opción: ")
        try:
            if opcion == 0:
                print("Sesión finalizada.")
                break
            elif opcion == 1:
                cajas.mostrar()
                print(f"\nClientes en cola: {cola.tamano}")
                cola.mostrar()
            elif opcion == 2:
                siguiente_transaccion, siguiente_credito = procesar_siguiente(
                    cajas, cola, creditos, bitacora, asesores,
                    siguiente_transaccion, siguiente_credito)
            elif opcion == 3:
                nombre = input("Nombre del cliente: ").strip()
                if not nombre:
                    print("El nombre no puede quedar vacío.")
                    continue
                print("Operaciones: 1) Depósito  2) Retiro  3) Solicitud de crédito")
                tipo = leer_entero("Tipo de operación: ", 1)
                if tipo not in (1, 2, 3):
                    print("Selecciona 1, 2 o 3.")
                    continue
                operacion = ("Depósito", "Retiro", "Solicitud de crédito")[tipo - 1]
                monto = leer_monto("Monto: $")
                cliente = Cliente(siguiente_cliente, nombre, operacion, monto)
                cola.enqueue(cliente)
                print(f"Turno registrado: {cliente}")
                siguiente_cliente += 1
            elif opcion == 4:
                print("Créditos activos (del más antiguo al más reciente):")
                creditos.mostrar_adelante()
                print("Créditos activos (recorrido inverso):")
                creditos.mostrar_atras()
            elif opcion == 5:
                identificador = leer_entero("ID del crédito a cerrar: ", 1)
                credito = creditos.eliminar(identificador)
                print(f"Crédito cerrado: {credito}" if credito else "No se encontró ese crédito.")
            elif opcion == 6:
                bitacora.mostrar()
            elif opcion == 7:
                bitacora.ordenar_burbuja("identificador")
                print("Bitácora ordenada por ID usando burbuja:")
                bitacora.mostrar()
            elif opcion == 8:
                ordenar_por_monto(bitacora)
                print("Bitácora ordenada por monto usando mergesort:")
                bitacora.mostrar()
            elif opcion == 9:
                print("Asesores y próximo turno:")
                asesores.mostrar()
            elif opcion == 10:
                print("Remesas (la primera que se procesa es la que está al tope):")
                remesas.mostrar()
                print(f"Tope: {remesas.peek()}")
            elif opcion == 11:
                descripcion = input("Descripción de la remesa: ").strip()
                if not descripcion:
                    print("La descripción no puede quedar vacía.")
                    continue
                monto = leer_monto("Monto: $")
                remesa = Remesa(siguiente_remesa, descripcion, monto)
                remesas.push(remesa)
                print(f"Remesa agregada: {remesa}")
                siguiente_remesa += 1
            elif opcion == 12:
                remesa = remesas.pop()
                print(f"Remesa procesada: {remesa}" if remesa else "No hay remesas pendientes.")
            else:
                print("Opción fuera del menú.")
        except (ValueError, IndexError) as error:
            print(f"No se pudo completar la operación: {error}")


if __name__ == "__main__":
    main()
