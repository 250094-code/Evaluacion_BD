# Guion para la defensa del proyecto

## Presentación

> Buenos días. Nuestro proyecto es una aplicación de consola que simula la
> atención de una sucursal bancaria. Permite registrar clientes en una fila,
> atender sus operaciones, administrar créditos activos y remesas, y consultar
> u ordenar la bitácora de transacciones.

## Problema y objetivo

> La sucursal necesita organizar a los clientes y sus operaciones. El objetivo
> del sistema es representar ese flujo con estructuras de datos creadas por
> nosotros, y mostrar cómo se conectan durante una atención.

## Recorrido de una atención

> Al iniciar hay diez clientes precargados en una cola FIFO. Al elegir
> “Atender siguiente cliente”, se consulta al primero de la fila y se busca un
> espacio disponible en la matriz de cajas. Después se asigna el siguiente
> asesor de una lista circular. Si el cliente solicita un crédito, se agrega a
> la lista doble de créditos activos. Al terminar, la operación se guarda en
> la lista simple de la bitácora y la caja se libera.

## Estructuras de datos

- **Nodo simple y nodo doble:** contienen el dato y los enlaces usados por las
  listas, la cola y la pila.
- **Matriz bidimensional:** representa las cajas; `None` indica una caja libre.
- **Cola FIFO:** mantiene los turnos en orden de llegada. `enqueue` agrega,
  `dequeue` atiende al primero y `peek` consulta el siguiente turno.
- **Lista doblemente enlazada:** guarda créditos activos y permite recorrerlos
  hacia adelante o hacia atrás. También permite cerrar un crédito por ID.
- **Lista circular:** reparte las atenciones entre asesores y vuelve al primero
  después del último.
- **Pila LIFO:** representa remesas pendientes; se procesa primero la última
  que se agregó.
- **Lista simplemente enlazada:** conserva las transacciones terminadas y
  permite recorrerlas, buscarlas y eliminarlas por clave.

## Ordenamientos

> La bitácora puede ordenarse por ID con el método burbuja y por monto con
> mergesort. Ambos algoritmos se implementaron manualmente, sin usar
> `sort()` ni `sorted()`. Mergesort divide y mezcla los nodos de la lista.

## Demostración sugerida

1. Mostrar el menú y consultar el estado de las cajas y la cola con la opción 1.
2. Atender un cliente con la opción 2 y señalar la caja, el asesor y el registro
   que se agrega a la bitácora.
3. Atender hasta que aparezca una solicitud de crédito y luego mostrar los
   créditos con la opción 4.
4. Mostrar la bitácora con la opción 6 y ordenarla por ID y por monto con las
   opciones 7 y 8.
5. Mostrar el turno de asesores con la opción 9 y la pila de remesas con la
   opción 10. Si se desea, agregar y procesar una remesa con las opciones 11 y
   12.

## Preguntas que pueden hacer

**¿Por qué la cola sirve para los turnos?**  
Porque atiende primero al cliente que llegó primero (FIFO).

**¿Cómo se reparte el trabajo entre asesores?**  
La referencia `actual` avanza al siguiente nodo de la lista circular en cada
atención. Al llegar al último, el enlace regresa al primero.

**¿Cómo se elimina un crédito sin romper la lista doble?**  
Se conectan entre sí el nodo anterior y el siguiente. Si el nodo está en un
extremo, se actualiza la cabeza o la cola. Luego se limpian los enlaces del
nodo eliminado.

**¿Cómo evita la lista circular un recorrido infinito al mostrarse?**  
Se guarda el primer nodo y se detiene el recorrido cuando se vuelve a llegar a
ese nodo.

**¿Qué diferencia hay entre los dos ordenamientos?**  
Burbuja compara elementos vecinos y los intercambia; mergesort parte la lista
en segmentos y luego los combina en orden. El primero ordena por ID y el
segundo por monto.

**¿Por qué la matriz usa listas de Python?**  
La consigna permite usar listas únicamente para la matriz bidimensional. Las
demás estructuras se construyeron con nodos y enlaces propios.

## Cierre

> Con este proyecto mostramos cómo varias estructuras pueden colaborar en un
> mismo proceso: la cola organiza la espera, la matriz asigna cajas, la lista
> circular reparte asesores, la lista doble administra créditos, la pila
> controla remesas y la lista simple conserva el historial. Gracias.
