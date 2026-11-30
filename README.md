# Proyecto Lógica: Katas de Python

Resolución de las katas de Python propuestas en el enunciado del proyecto.
Cada ejercicio del archivo `katas_python.py` va encabezado con un comentario que contiene su enunciado.

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `katas_python.py` | Soluciones a todas las katas (1–34 y 36–41), cada una con su enunciado en un comentario |
| `README.md` | Este documento, con los pasos seguidos durante el proyecto |

## Cómo ejecutarlo

Requiere Python 3.8 o superior. No necesita instalar librerías externas.

```bash
python katas_python.py
```

Algunas katas piden datos por teclado (8, 11, 31, 38 y 41). Si prefieres ejecutar el
archivo sin interacción, cambia la constante `EJECUTAR_INTERACTIVOS = True` a `False`
al principio del archivo.

## Pasos seguidos durante el proyecto

1. **Lectura del enunciado.** Revisé las 25+ katas y las agrupé por tema para planificar el trabajo.
   Detecté que el enunciado salta del ejercicio 34 al 36, así que mantuve esa numeración original.
2. **Estructura del archivo.** Un único archivo `.py`, con cada ejercicio precedido por un
   comentario con su enunciado, la solución en forma de función (o programa) y una pequeña
   prueba con `print` para comprobar el resultado.
3. **Resolución por bloques temáticos:**
   - **Diccionarios, listas y cadenas (1, 3, 12, 25, 28–30, 32):** recorridos con `for`, métodos de
     cadenas (`split`, `lower`, `replace`), `sorted`, `set` y diccionarios.
   - **Programación funcional (2, 4, 7, 9, 12–24, 26, 33):** uso de `map()`, `filter()`,
     `reduce()` (módulo `functools`) y funciones `lambda`.
   - **Funciones y recursividad (5, 6, 27):** parámetros por defecto, devolución de tuplas y
     factorial recursivo.
   - **Manejo de excepciones (8, 10, 11, 31):** `try / except / else`, y una excepción
     personalizada (`ListaVaciaError`) que hereda de `Exception`.
   - **Condicionales (38–41):** `if / elif / else` para franjas horarias, calificaciones, áreas de
     figuras y descuentos en una compra.
   - **Funciones con argumentos variables (37):** `procesar_texto` usa `*args` para despachar a
     `contar_palabras`, `reemplazar_palabras` y `eliminar_palabra`.
   - **Programación orientada a objetos (34, 36):** clases `Arbol` y `UsuarioBanco` con
     atributos, métodos y errores controlados.
   - **Módulos:** `math` (para `pi`) y `functools` (para `reduce`).
4. **Pruebas.** Ejecuté el archivo completo comprobando casos normales y casos límite
   (lista vacía, división por cero, valores no numéricos, saldo insuficiente, etc.).
5. **Subida a GitHub.** Creé el repositorio, añadí los archivos y los subí con `git`.

## Decisiones de diseño y puntos a tener en cuenta

- **Kata 13:** las letras se pasan a minúsculas y se eliminan repetidas con `set` antes de
  aplicar `map()`, de modo que `"Hola"` y `"hola"` no generen tuplas duplicadas.
- **Kata 20:** se excluyen los `bool` explícitamente, porque en Python `True` es una subclase de `int`.
- **Kata 28:** devuelve `None` si no hay elementos duplicados.
- **Kata 36:** en el caso de uso, Bob tiene 70 tras ingresar 20, por lo que la transferencia
  de 80 unidades **falla con un error de saldo insuficiente**, que se captura con
  `try / except`. Este es el comportamiento esperado según el enunciado ("lanzará un error
  en caso de no poder hacerse"). Después Alicia retira 50 de su saldo de 100.
- **Kata 38:** franjas elegidas: día de 6:00 a 13:59, tarde de 14:00 a 20:59 y noche de 21:00 a 5:59.
- **Kata 41:** si el cupón supera el precio, el precio final se limita a 0€.

## Conocimientos demostrados

- Tipos de datos básicos y funciones incorporadas
- Estructuras de datos (listas, tuplas, diccionarios, conjuntos) y sus métodos
- Condicionales
- Estructuras de iteración
- Funciones (recursivas, `lambda`, con parámetros por defecto y `*args`)
- Clases y programación orientada a objetos
- Uso de módulos (`math`, `functools`)
