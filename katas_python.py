"""
PROYECTO LÓGICA: Katas de Python
Resolución de las katas planteadas en el enunciado.
"""

import math
from functools import reduce

# =============================================================================
# 1. Escribe una función que reciba una cadena de texto como parámetro y devuelva
# un diccionario con las frecuencias de cada letra en la cadena. Los espacios no
# deben ser considerados.
# =============================================================================
def frecuencia_letras(texto):
    frecuencias = {}
    for letra in texto:
        if letra != " ":
            frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias


print("--- Kata 1 ---")
print(frecuencia_letras("hola mundo"))


# =============================================================================
# 2. Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map()
# =============================================================================
def dobles(numeros):
    return list(map(lambda x: x * 2, numeros))


print("--- Kata 2 ---")
print(dobles([1, 2, 3, 4]))


# =============================================================================
# 3. Escribe una función que tome una lista de palabras y una palabra objetivo como
# parámetros. La función debe devolver una lista con todas las palabras de la lista
# original que contengan la palabra objetivo.
# =============================================================================
def palabras_que_contienen(palabras, objetivo):
    return [palabra for palabra in palabras if objetivo in palabra]


print("--- Kata 3 ---")
print(palabras_que_contienen(["casa", "casino", "perro", "cosa"], "cas"))


# =============================================================================
# 4. Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map()
# =============================================================================
def diferencia_listas(lista1, lista2):
    return list(map(lambda a, b: a - b, lista1, lista2))


print("--- Kata 4 ---")
print(diferencia_listas([10, 20, 30], [1, 2, 3]))


# =============================================================================
# 5. Escribe una función que tome una lista de números como parámetro y un valor
# opcional nota_aprobado, que por defecto es 5. La función debe calcular la media de
# los números en la lista y determinar si la media es mayor o igual que nota_aprobado.
# Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función
# debe devolver una tupla que contenga la media y el estado.
# =============================================================================
def media_y_estado(numeros, nota_aprobado=5):
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


print("--- Kata 5 ---")
print(media_y_estado([6, 7, 8]))
print(media_y_estado([3, 4, 5]))
print(media_y_estado([3, 4, 5], nota_aprobado=4))


# =============================================================================
# 6. Escribe una función que calcule el factorial de un número de manera recursiva.
# =============================================================================
def factorial(n):
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


print("--- Kata 6 ---")
print(factorial(5))


# =============================================================================
# 7. Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map()
# =============================================================================
def tuplas_a_strings(lista_tuplas):
    return list(map(lambda t: " ".join(map(str, t)), lista_tuplas))


print("--- Kata 7 ---")
print(tuplas_a_strings([("Ana", 25), ("Luis", 30), ("Marta", 22)]))


# =============================================================================
# 8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el
# usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas
# excepciones de manera adecuada. Asegúrate de mostrar un mensaje indicando si la
# división fue exitosa o no.
# =============================================================================
def dividir_numeros():
    try:
        a = float(input("Introduce el dividendo: "))
        b = float(input("Introduce el divisor: "))
        resultado = a / b
    except ValueError:
        print("Error: debes introducir valores numéricos. La división no se pudo realizar.")
    except ZeroDivisionError:
        print("Error: no se puede dividir por cero. La división no se pudo realizar.")
    else:
        print(f"División exitosa: {a} / {b} = {resultado}")


print("--- Kata 8 ---")
if EJECUTAR_INTERACTIVOS:
    dividir_numeros()


# =============================================================================
# 9. Escribe una función que tome una lista de nombres de mascotas como parámetro y
# devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista
# de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].
# Usa la función filter()
# =============================================================================
def mascotas_permitidas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, mascotas))


print("--- Kata 9 ---")
print(mascotas_permitidas(["Perro", "Tigre", "Gato", "Oso", "Hámster", "Mapache"]))


# =============================================================================
# 10. Escribe una función que reciba una lista de números y calcule su promedio. Si la
# lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
# =============================================================================
class ListaVaciaError(Exception):
    """Se lanza cuando se intenta calcular el promedio de una lista vacía."""

    def __init__(self, mensaje="La lista está vacía: no se puede calcular el promedio"):
        super().__init__(mensaje)


def promedio_con_excepcion(numeros):
    if not numeros:
        raise ListaVaciaError()
    return sum(numeros) / len(numeros)


print("--- Kata 10 ---")
for prueba in ([1, 2, 3, 4], []):
    try:
        print(f"Promedio de {prueba}: {promedio_con_excepcion(prueba)}")
    except ListaVaciaError as error:
        print(f"Error: {error}")


# =============================================================================
# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario
# ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo,
# menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
# =============================================================================
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120")
    except ValueError as error:
        print(f"Edad no válida: {error}")
    else:
        print(f"Tu edad es {edad} años.")


print("--- Kata 11 ---")
if EJECUTAR_INTERACTIVOS:
    pedir_edad()


# =============================================================================
# 12. Genera una función que al recibir una frase devuelva una lista con la longitud
# de cada palabra. Usa la función map()
# =============================================================================
def longitud_palabras(frase):
    return list(map(len, frase.split()))


print("--- Kata 12 ---")
print(longitud_palabras("Aprender Python es muy divertido"))


# =============================================================================
# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista
# de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar
# repetidas. Usa la función map()
# =============================================================================
def mayus_minus(caracteres):
    letras_unicas = sorted(set(c.lower() for c in caracteres if c.isalpha()))
    return list(map(lambda c: (c.upper(), c.lower()), letras_unicas))


print("--- Kata 13 ---")
print(mayus_minus("Hola Mundo"))


# =============================================================================
# 14. Crea una función que retorne las palabras de una lista de palabras que comience
# con una letra en especifico. Usa la función filter()
# =============================================================================
def palabras_que_empiezan_por(palabras, letra):
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))


print("--- Kata 14 ---")
print(palabras_que_empiezan_por(["Casa", "perro", "cielo", "Gato", "coche"], "c"))


# =============================================================================
# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
# =============================================================================
sumar_tres = lambda lista: [x + 3 for x in lista]

print("--- Kata 15 ---")
print(sumar_tres([1, 2, 3, 4]))


# =============================================================================
# 16. Escribe una función que tome una cadena de texto y un número entero n como
# parámetros y devuelva una lista de todas las palabras que sean más largas que n.
# Usa la función filter()
# =============================================================================
def palabras_mas_largas_que(texto, n):
    return list(filter(lambda p: len(p) > n, texto.split()))


print("--- Kata 16 ---")
print(palabras_mas_largas_que("El rápido zorro marrón salta sobre el perro", 4))


# =============================================================================
# 17. Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos setenta y
# dos (572). Usa la función reduce()
# =============================================================================
def digitos_a_numero(digitos):
    return reduce(lambda acumulado, d: acumulado * 10 + d, digitos)


print("--- Kata 17 ---")
print(digitos_a_numero([5, 7, 2]))


# =============================================================================
# 18. Escribe un programa en Python que cree una lista de diccionarios que contenga
# información de estudiantes (nombre, edad, calificación) y use la función filter
# para extraer a los estudiantes con una calificación mayor o igual a 90.
# Usa la función filter()
# =============================================================================
estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 85},
    {"nombre": "Marta", "edad": 21, "calificacion": 90},
    {"nombre": "Pedro", "edad": 23, "calificacion": 70},
]
sobresalientes = list(filter(lambda e: e["calificacion"] >= 90, estudiantes))

print("--- Kata 18 ---")
print(sobresalientes)


# =============================================================================
# 19. Crea una función lambda que filtre los números impares de una lista dada.
# =============================================================================
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

print("--- Kata 19 ---")
print(filtrar_impares([1, 2, 3, 4, 5, 6, 7]))


# =============================================================================
# 20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo
# con los valores int. Usa la función filter()
# =============================================================================
def solo_enteros(lista):
    return list(filter(lambda x: isinstance(x, int) and not isinstance(x, bool), lista))


print("--- Kata 20 ---")
print(solo_enteros([1, "hola", 2, "mundo", 3, "python"]))


# =============================================================================
# 21. Crea una función que calcule el cubo de un número dado mediante una función
# lambda
# =============================================================================
cubo = lambda x: x ** 3

print("--- Kata 21 ---")
print(cubo(3))


# =============================================================================
# 22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.
# Usa la función reduce().
# =============================================================================
def producto_total(numeros):
    return reduce(lambda a, b: a * b, numeros)


print("--- Kata 22 ---")
print(producto_total([1, 2, 3, 4, 5]))


# =============================================================================
# 23. Concatena una lista de palabras. Usa la función reduce().
# =============================================================================
def concatenar_palabras(palabras):
    return reduce(lambda a, b: a + b, palabras)


print("--- Kata 23 ---")
print(concatenar_palabras(["Python", " ", "es", " ", "genial"]))


# =============================================================================
# 24. Calcula la diferencia total en los valores de una lista. Usa la función reduce().
# =============================================================================
def diferencia_total(numeros):
    return reduce(lambda a, b: a - b, numeros)


print("--- Kata 24 ---")
print(diferencia_total([100, 20, 10, 5]))


# =============================================================================
# 25. Crea una función que cuente el número de caracteres en una cadena de texto dada.
# =============================================================================
def contar_caracteres(texto):
    contador = 0
    for _ in texto:
        contador += 1
    return contador


print("--- Kata 25 ---")
print(contar_caracteres("Hola, mundo"))


# =============================================================================
# 26. Crea una función lambda que calcule el resto de la división entre dos números
# dados.
# =============================================================================
resto = lambda a, b: a % b

print("--- Kata 26 ---")
print(resto(17, 5))


# =============================================================================
# 27. Crea una función que calcule el promedio de una lista de números.
# =============================================================================
def promedio(numeros):
    return sum(numeros) / len(numeros)


print("--- Kata 27 ---")
print(promedio([10, 20, 30, 40]))


# =============================================================================
# 28. Crea una función que busque y devuelva el primer elemento duplicado en una lista
# dada.
# =============================================================================
def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


print("--- Kata 28 ---")
print(primer_duplicado([1, 2, 3, 4, 2, 5, 3]))
print(primer_duplicado([1, 2, 3]))


# =============================================================================
# 29. Crea una función que convierta una variable en una cadena de texto y enmascare
# todos los caracteres con el carácter '#', excepto los últimos cuatro.
# =============================================================================
def enmascarar(variable):
    texto = str(variable)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]


print("--- Kata 29 ---")
print(enmascarar(1234567890))
print(enmascarar("contraseña"))


# =============================================================================
# 30. Crea una función que determine si dos palabras son anagramas, es decir, si están
# formadas por las mismas letras pero en diferente orden.
# =============================================================================
def son_anagramas(palabra1, palabra2):
    p1 = palabra1.lower().replace(" ", "")
    p2 = palabra2.lower().replace(" ", "")
    return p1 != p2 and sorted(p1) == sorted(p2)


print("--- Kata 30 ---")
print(son_anagramas("roma", "amor"))
print(son_anagramas("hola", "adios"))


# =============================================================================
# 31. Crea una función que solicite al usuario ingresar una lista de nombres y luego
# solicite un nombre para buscar en esa lista. Si el nombre está en la lista, se
# imprime un mensaje indicando que fue encontrado, de lo contrario, se lanza una
# excepción.
# =============================================================================
def buscar_nombre():
    entrada = input("Introduce una lista de nombres separados por comas: ")
    nombres = [n.strip() for n in entrada.split(",") if n.strip()]
    buscado = input("Introduce el nombre a buscar: ").strip()
    if buscado in nombres:
        print(f"El nombre '{buscado}' fue encontrado en la lista.")
    else:
        raise ValueError(f"El nombre '{buscado}' no está en la lista.")


print("--- Kata 31 ---")
if EJECUTAR_INTERACTIVOS:
    try:
        buscar_nombre()
    except ValueError as error:
        print(f"Error: {error}")


# =============================================================================
# 32. Crea una función que tome un nombre completo y una lista de empleados, busque
# el nombre completo en la lista y devuelve el puesto del empleado si está en la
# lista, de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
# =============================================================================
def buscar_puesto(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre"].lower() == nombre_completo.lower():
            return empleado["puesto"]
    return f"{nombre_completo} no trabaja aquí."


empleados = [
    {"nombre": "Ana García", "puesto": "Desarrolladora"},
    {"nombre": "Luis Pérez", "puesto": "Diseñador"},
    {"nombre": "Marta López", "puesto": "Directora"},
]

print("--- Kata 32 ---")
print(buscar_puesto("Luis Pérez", empleados))
print(buscar_puesto("Juan Gómez", empleados))


# =============================================================================
# 33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.
# =============================================================================
sumar_listas = lambda l1, l2: [a + b for a, b in zip(l1, l2)]

print("--- Kata 33 ---")
print(sumar_listas([1, 2, 3], [10, 20, 30]))


# =============================================================================
# 34. Crea la clase Arbol, define un árbol genérico con un tronco y ramas como
# atributos. Los métodos disponibles son: crecer_tronco, nueva_rama, crecer_ramas,
# quitar_rama e info_arbol. El objetivo es implementar estos métodos para manipular
# la estructura del árbol.
#
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
# 6. Implementar el método info_arbol para devolver información sobre la longitud del
#    tronco, el número de ramas y las longitudes de las mismas.
#
# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.
# =============================================================================
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print(f"No existe ninguna rama en la posición {posicion}.")

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "num_ramas": len(self.ramas),
            "longitud_ramas": self.ramas,
        }


print("--- Kata 34 ---")
mi_arbol = Arbol()
mi_arbol.crecer_tronco()
mi_arbol.nueva_rama()
mi_arbol.crecer_ramas()
mi_arbol.nueva_rama()
mi_arbol.nueva_rama()
mi_arbol.quitar_rama(2)
print(mi_arbol.info_arbol())


# =============================================================================
# 36. Crea la clase UsuarioBanco, representa a un usuario de un banco con su nombre,
# saldo y si tiene o no cuenta corriente. Proporciona métodos para realizar
# operaciones como retirar dinero, transferir dinero desde otro usuario y agregar
# dinero al saldo.
#
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False.
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario.
#    Lanzará un error en caso de no poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde otro
#    usuario al usuario actual. Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
#
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial
#    de 50, ambos con cuenta corriente.
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
# =============================================================================
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente.")
        if cantidad > self.saldo:
            raise ValueError(f"Saldo insuficiente: {self.nombre} tiene {self.saldo} y quiere retirar {cantidad}.")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        """Transfiere dinero DESDE otro_usuario HACIA el usuario actual."""
        if not (self.cuenta_corriente and otro_usuario.cuenta_corriente):
            raise ValueError("Ambos usuarios deben tener cuenta corriente para transferir.")
        otro_usuario.retirar_dinero(cantidad)  # lanza error si no tiene saldo suficiente
        self.agregar_dinero(cantidad)

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad

    def __str__(self):
        return f"{self.nombre}: saldo {self.saldo}"


print("--- Kata 36 ---")
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

bob.agregar_dinero(20)
print(alicia, "|", bob)

try:
    alicia.transferir_dinero(bob, 80)  # Bob solo tiene 70 -> error
except ValueError as error:
    print(f"Error en la transferencia: {error}")

try:
    alicia.retirar_dinero(50)
except ValueError as error:
    print(f"Error al retirar: {error}")
print(alicia, "|", bob)


# =============================================================================
# 37. Crea una función llamada procesar_texto que procesa un texto según la opción
# especificada: contar_palabras, reemplazar_palabras, eliminar_palabra. Estas
# opciones son otras funciones que tenemos que definir primero y llamar dentro de la
# función procesar_texto.
#
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece
#    cada palabra en el texto. Tiene que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del
#    texto por una palabra_nueva. Tiene que devolver el texto con el remplazo de palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene
#    que devolver el texto con la palabra eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción (entre "contar",
#    "reemplazar", "eliminar") y un número de argumentos variable según la opción indicada.
#
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto
# =============================================================================
def contar_palabras(texto):
    conteo = {}
    for palabra in texto.split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)


def eliminar_palabra(texto, palabra):
    return " ".join(p for p in texto.split() if p != palabra)


def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    else:
        return f"Opción '{opcion}' no válida. Usa 'contar', 'reemplazar' o 'eliminar'."


print("--- Kata 37 ---")
texto_ejemplo = "el gato y el perro juegan con el balón"
print(procesar_texto(texto_ejemplo, "contar"))
print(procesar_texto(texto_ejemplo, "reemplazar", "gato", "loro"))
print(procesar_texto(texto_ejemplo, "eliminar", "el"))
print(procesar_texto(texto_ejemplo, "otra"))


# =============================================================================
# 38. Genera un programa que nos diga si es de noche, de día o tarde según la hora
# proporcionada por el usuario.
# =============================================================================
def momento_del_dia():
    try:
        hora = int(input("Introduce la hora (0-23): "))
    except ValueError:
        print("Debes introducir un número entero.")
        return
    if hora < 0 or hora > 23:
        print("La hora debe estar entre 0 y 23.")
    elif 6 <= hora < 14:
        print("Es de día.")
    elif 14 <= hora < 21:
        print("Es de tarde.")
    else:
        print("Es de noche.")


print("--- Kata 38 ---")
if EJECUTAR_INTERACTIVOS:
    momento_del_dia()


# =============================================================================
# 39. Escribe un programa que determine qué calificación en texto tiene un alumno en
# base a su calificación numérica. Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
# =============================================================================
def calificacion_texto(nota):
    if nota < 0 or nota > 100:
        return "Nota fuera de rango (0-100)"
    elif nota <= 69:
        return "insuficiente"
    elif nota <= 79:
        return "bien"
    elif nota <= 89:
        return "muy bien"
    else:
        return "excelente"


print("--- Kata 39 ---")
for nota in (45, 75, 85, 95, 120):
    print(f"{nota}: {calificacion_texto(nota)}")


# =============================================================================
# 40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser
# "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios
# para calcular el área de la figura).
# =============================================================================
def calcular_area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        (radio,) = datos
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return base * altura / 2
    else:
        return f"Figura '{figura}' no reconocida."


print("--- Kata 40 ---")
print(calcular_area("rectangulo", (4, 5)))
print(round(calcular_area("circulo", (3,)), 2))
print(calcular_area("triangulo", (6, 4)))


# =============================================================================
# 41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice
# condicionales para determinar el monto final de una compra en una tienda en línea,
# después de aplicar un descuento. El programa debe hacer lo siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor
#    del cupón sea válido (es decir, mayor a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para
#    llevar a cabo estas acciones en tu programa de Python.
# =============================================================================
def compra_con_descuento():
    try:
        precio = float(input("Introduce el precio original del artículo (€): "))
    except ValueError:
        print("Precio no válido.")
        return
    respuesta = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
    precio_final = precio

    if respuesta in ("sí", "si"):
        try:
            cupon = float(input("Introduce el valor del cupón (€): "))
        except ValueError:
            print("Valor de cupón no válido. No se aplica descuento.")
        else:
            if cupon > 0:
                precio_final = max(precio - cupon, 0)
                print(f"Descuento de {cupon}€ aplicado.")
            else:
                print("El cupón no es válido (debe ser mayor que cero). No se aplica descuento.")
    elif respuesta == "no":
        print("Compra sin descuento.")
    else:
        print("Respuesta no reconocida. Se continúa sin descuento.")

    print(f"Precio final de la compra: {precio_final:.2f}€")


print("--- Kata 41 ---")
if EJECUTAR_INTERACTIVOS:
    compra_con_descuento()
