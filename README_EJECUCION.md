# Cómo ejecutar la aplicación paso a paso

Estas instrucciones son para Windows y PowerShell. La aplicación no requiere
instalar paquetes externos; necesita Python 3.

## 1. Abrir la carpeta del proyecto

En el Explorador de archivos, abre la carpeta `Evaluacion_BD`. También puedes
abrir PowerShell y cambiar a la carpeta del proyecto. Por ejemplo:

```powershell
cd C:\Users\jonhy\Evaluacion_BD
```

Si el proyecto está guardado en otra ubicación, usa esa ruta en el comando.

## 2. Comprobar que Python esté disponible

En PowerShell, escribe:

```powershell
python --version
```

Debe aparecer una versión de Python 3. Si el comando no se reconoce, instala
Python 3 y vuelve a abrir PowerShell. En algunos equipos, también funciona:

```powershell
py --version
```

## 3. Iniciar el programa

Desde la carpeta que contiene `main.py`, ejecuta:

```powershell
python main.py
```

Si tu equipo usa el lanzador `py`, ejecuta:

```powershell
py main.py
```

Al iniciar, aparecerá el menú y se cargarán automáticamente diez clientes en
la cola, además de créditos y remesas de ejemplo.

## 4. Probar el flujo principal

Escribe el número de una opción y presiona **Enter**:

1. Elige `1` para ver las cajas y los clientes que esperan.
2. Elige `2` para atender al siguiente cliente. La aplicación mostrará su caja,
   el asesor asignado y el resultado de la operación.
3. Repite la opción `2`. Cuando atiendas una solicitud de crédito, el registro
   se agregará a los créditos activos.
4. Elige `4` para ver los créditos en ambos sentidos; `5` permite cerrar uno
   usando su ID.
5. Elige `6` para consultar las transacciones finalizadas. Las opciones `7` y
   `8` ordenan la bitácora por ID y por monto, respectivamente.
6. Elige `9` para ver el orden circular de asesores y quién sigue.
7. Elige `10` para consultar las remesas; `11` agrega una y `12` procesa la que
   está en el tope de la pila.
8. Elige `0` para salir.

## 5. Registrar un cliente manualmente

Elige la opción `3`, escribe su nombre y selecciona una operación: depósito,
retiro o solicitud de crédito. Después captura un monto mayor que cero. El
cliente recibirá un ID y se agregará al final de la cola.

## 6. Hacer una simulación completa correctamente

Para que la demostración muestre el flujo de principio a fin, sigue esta
secuencia desde un inicio nuevo:

1. Selecciona `1` y confirma que hay diez clientes esperando y que las seis
   cajas están libres.
2. Selecciona `2` para atender al primer cliente. Anota el ID de transacción,
   la caja y el asesor que muestra el programa. La atención termina en esa
   misma operación y la caja vuelve a quedar disponible.
3. Selecciona `1` otra vez. La cola debe tener un cliente menos.
4. Selecciona `2` dos veces más. Se atienden los clientes 102 y 103 en orden;
   el tercero solicita crédito, así que también se genera un crédito activo.
5. Selecciona `4` para encontrar el crédito nuevo y ver la lista en ambos
   sentidos. El ID asignado comienza en 504. Puedes usar `5` para cerrarlo,
   pero hazlo después de mostrarlo si quieres conservarlo durante la demo.
6. Selecciona `6` para ver las tres operaciones terminadas. Luego usa `7` para
   ordenarlas por ID y `8` para ordenarlas por monto.
7. Selecciona `9` para mostrar el turno de asesores. Al atender clientes, el
   asesor próximo avanza circularmente y vuelve a Ana después de Sofía.
8. Selecciona `10` para ver la pila de remesas y su tope. Usa `11` para agregar
   una remesa de prueba, por ejemplo `Remesa de demostración` con monto `2500`,
   y luego `12` para procesar esa misma remesa, que queda arriba de la pila.
9. Para comprobar que la fila también acepta nuevos turnos, usa `3`, captura un
   nombre ficticio, elige una operación y un monto; vuelve a `1` para verlo al
   final de la cola y a `2` para atenderlo.
10. Selecciona `0` para terminar la simulación.

### Recomendaciones para que la demostración salga bien

- Inicia de nuevo el programa si quieres repetir la demostración con los datos
  originales: las estructuras viven en memoria y cambian durante la sesión.
- Usa nombres y montos ficticios; no ingreses información bancaria real.
- Escribe una opción y presiona Enter. Para cada captura de datos, sigue el
  mensaje que aparece en pantalla.
- No cierres el programa antes de mostrar la bitácora y las estructuras que
  quieras explicar; salir termina la sesión y sus datos de prueba.

## 7. Solución de problemas

- **“No se reconoce `python`”**: prueba `py main.py`. Si tampoco se reconoce,
  instala Python 3 y reinicia la terminal.
- **“No se encuentra `main.py`”**: verifica que la terminal esté dentro de la
  carpeta del proyecto. Usa `dir` para confirmar que el archivo aparezca.
- **Entrada inválida**: escribe el número solicitado y presiona Enter. Para el
  monto, usa un valor numérico, por ejemplo `1250` o `1250.50`.

Para terminar una ejecución, selecciona `0`. Si cierras la ventana directamente,
los datos de la simulación se pierden porque se mantienen en memoria durante la
sesión.
