# ============================================
# APUNTES BASICOS DE PYTHON
# ============================================

# ============================================
# 1. VARIABLES Y TIPOS DE DATOS
# ============================================

# Numeros enteros (int)
edad = 25
numero_negativo = -10

# Numeros decimales (float)
precio = 19.99
temperatura = -5.5

# Cadenas de texto (str)
nombre = "Juan"
apellido = 'Garcia'
mensaje = """Este es un
texto multilinea"""

# Booleanos (bool)
es_mayor_edad = True
tiene_permiso = False

# Concatenación de strings y números. con la coma
# Mostrar valores
print("Nombre:", nombre)
print("Edad:", edad)
precio_string = str(precio)
print("Si" + {precio + temperatura})

# ============================================
# 2. OPERACIONES BASICAS
# ============================================

# Operaciones aritmeticas
suma = 10 + 5          # 15
resta = 10 - 5         # 5
multiplicacion = 10 * 5  # 50
division = 10 / 5      # 2.0 (siempre devuelve float)
division_entera = 10 // 3  # 3
modulo = 10 % 3        # 1 (resto de la division)
potencia = 2 ** 3      # 8 (2 elevado a 3)

# Operaciones con strings
nombre_completo = nombre + " " + apellido  # Concatenacion
repetir = "Hola " * 3  # "Hola Hola Hola "

# ============================================
# 3. ENTRADA DE DATOS
# ============================================

# input() siempre devuelve un string
# nombre_usuario = input("Ingresa tu nombre: ")
# edad_usuario = int(input("Ingresa tu edad: "))  # Convertir a entero

# ============================================
# 4. ESTRUCTURAS DE DATOS
# ============================================

# LISTAS (mutables, ordenadas)
frutas = ["manzana", "banana", "naranja"]
numeros = [1, 2, 3, 4, 5]
mixta = [1, "texto", True, 3.14]

# Acceder a elementos (indice empieza en 0)
print(frutas[0])      # "manzana"
print(frutas[-1])     # "naranja" (ultimo elemento)

# Modificar elementos
frutas[1] = "pera"

# Metodos de listas
frutas.append("uva")           # Agregar al final
frutas.insert(0, "fresa")      # Insertar en posicion
frutas.remove("pera")          # Eliminar por valor
elemento = frutas.pop()        # Eliminar y devolver ultimo
frutas.extend(["kiwi", "mango"])  # Agregar multiples

# Slicing (rebanado)
print(numeros[1:4])    # [2, 3, 4] (desde indice 1 hasta 3)
print(numeros[:3])     # [1, 2, 3] (desde inicio hasta 2)
print(numeros[2:])     # [3, 4, 5] (desde indice 2 hasta final)

# TUPLAS (inmutables, ordenadas)
coordenadas = (10, 20)
punto = (5, 10, 15)
# coordenadas[0] = 15  # ERROR: las tuplas no se pueden modificar

# DICCIONARIOS (pares clave-valor)
persona = {
    "nombre": "Ana",
    "edad": 30,
    "ciudad": "Madrid"
}

# Acceder a valores
print(persona["nombre"])       # "Ana"
print(persona.get("edad"))     # 30

# Modificar y agregar
persona["edad"] = 31
persona["profesion"] = "Ingeniera"

# Metodos de diccionarios
claves = persona.keys()        # Obtener todas las claves
valores = persona.values()     # Obtener todos los valores
items = persona.items()        # Obtener pares (clave, valor)

# CONJUNTOS (sin duplicados, sin orden)
numeros_unicos = {1, 2, 3, 4, 5}
otro_conjunto = set([1, 2, 2, 3, 3, 4])  # {1, 2, 3, 4}

# ============================================
# 5. CONDICIONALES
# ============================================

edad = 18

if edad >= 18:
    print("Eres mayor de edad")
elif edad >= 13:
    print("Eres adolescente")
else:
    print("Eres menor de edad")

# Operadores de comparacion: ==, !=, <, >, <=, >=
# Operadores logicos: and, or, not

nota = 85
if nota >= 60 and nota < 70:
    print("Aprobado")
elif nota >= 70 and nota < 90:
    print("Notable")
elif nota >= 90:
    print("Sobresaliente")
else:
    print("Suspenso")

# Operador ternario
mensaje = "Mayor" if edad >= 18 else "Menor"

# ============================================
# 6. BUCLES
# ============================================

# BUCLE FOR (para iterar sobre secuencias)
for fruta in frutas:
    print(fruta)

# Iterar con indice
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 10, 2):  # Desde 2 hasta 9, de 2 en 2
    print(i)

# Iterar sobre diccionario
for clave, valor in persona.items():
    print(f"{clave}: {valor}")

# enumerate() para obtener indice y valor
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")

# BUCLE WHILE
contador = 0
while contador < 5:
    print(contador)
    contador += 1

# Control de bucles
for numero in range(10):
    if numero == 3:
        continue  # Saltar a la siguiente iteracion
    if numero == 7:
        break     # Salir del bucle
    print(numero)

# ============================================
# 7. FUNCIONES
# ============================================

# Funcion basica
def saludar():
    print("Hola!")

# Funcion con parametros
def saludar_persona(nombre):
    print(f"Hola, {nombre}!")

# Funcion con valor de retorno
def sumar(a, b):
    return a + b

# Funcion con parametros por defecto
def presentar(nombre, edad=18):
    return f"Me llamo {nombre} y tengo {edad} anos"

# Funcion con multiples retornos
def operaciones(a, b):
    suma = a + b
    resta = a - b
    return suma, resta

# Funcion con argumentos variables
def sumar_todos(*numeros):
    total = 0
    for num in numeros:
        total += num
    return total

# Funcion con argumentos clave-valor
def crear_perfil(**datos):
    return datos

# Llamar funciones
saludar()
saludar_persona("Carlos")
resultado = sumar(5, 3)
s, r = operaciones(10, 5)
total = sumar_todos(1, 2, 3, 4, 5)
perfil = crear_perfil(nombre="Luis", edad=25, ciudad="Barcelona")

# ============================================
# 8. COMPRENSION DE LISTAS
# ============================================

# Crear listas de forma compacta
cuadrados = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

pares = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Comprension de diccionarios
cuadrados_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# ============================================
# 9. MANEJO DE STRINGS
# ============================================

texto = "Hola Mundo"

# Metodos comunes
print(texto.upper())        # "HOLA MUNDO"
print(texto.lower())        # "hola mundo"
print(texto.capitalize())   # "Hola mundo"
print(texto.title())        # "Hola Mundo"
print(texto.strip())        # Eliminar espacios al inicio/final
print(texto.replace("Mundo", "Python"))  # "Hola Python"
print(texto.split())        # ["Hola", "Mundo"]

# Verificaciones
print(texto.startswith("Hola"))  # True
print(texto.endswith("Mundo"))   # True
print("Hola" in texto)           # True
print(texto.isdigit())           # False
print(texto.isalpha())           # False (tiene espacio)

# f-strings (formateo moderno)
nombre = "Ana"
edad = 25
mensaje = f"Me llamo {nombre} y tengo {edad} anos"
calculo = f"El resultado es {10 + 5}"

# ============================================
# 10. MANEJO DE ERRORES (TRY-EXCEPT)
# ============================================

try:
    numero = int("abc")  # Esto causara un error
except ValueError:
    print("Error: No se puede convertir a numero")
except ZeroDivisionError:
    print("Error: Division por cero")
except Exception as e:
    print(f"Error inesperado: {e}")
else:
    print("No hubo errores")
finally:
    print("Esto se ejecuta siempre")

# ============================================
# 11. TRABAJAR CON ARCHIVOS
# ============================================

# Escribir archivo
with open("archivo.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Primera linea\n")
    archivo.write("Segunda linea\n")

# Leer archivo completo
with open("archivo.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
    print(contenido)

# Leer linea por linea
with open("archivo.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.strip())

# Leer todas las lineas en una lista
with open("archivo.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()

# Agregar al archivo
with open("archivo.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Linea adicional\n")

# ============================================
# 12. CLASES Y OBJETOS (POO BASICO)
# ============================================

class Persona:
    # Constructor
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    # Metodo
    def presentarse(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} anos"

    # Metodo con parametros
    def cumplir_anos(self):
        self.edad += 1

# Crear objeto (instancia)
persona1 = Persona("Carlos", 30)
print(persona1.presentarse())
persona1.cumplir_anos()

# Herencia
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def estudiar(self):
        return f"{self.nombre} esta estudiando {self.carrera}"

estudiante1 = Estudiante("Maria", 20, "Ingenieria")
print(estudiante1.estudiar())

# ============================================
# 13. MODULOS Y IMPORTACIONES
# ============================================

# Importar modulos estandar
import math
import random
import datetime

# Usar funciones del modulo
print(math.sqrt(16))           # 4.0
print(math.pi)                 # 3.141592...
print(random.randint(1, 10))   # Numero aleatorio entre 1 y 10
print(datetime.datetime.now()) # Fecha y hora actual

# Importar funciones especificas
from math import sqrt, pow
print(sqrt(25))  # 5.0

# Importar con alias
import datetime as dt
hoy = dt.date.today()

# ============================================
# 14. FUNCIONES UTILES INCORPORADAS
# ============================================

# len() - longitud
print(len([1, 2, 3, 4, 5]))  # 5
print(len("Python"))         # 6

# type() - tipo de dato
print(type(42))              # <class 'int'>
print(type("texto"))         # <class 'str'>

# range() - secuencia de numeros
list(range(5))               # [0, 1, 2, 3, 4]

# sum() - sumar elementos
print(sum([1, 2, 3, 4, 5]))  # 15

# min() y max()
print(min([5, 2, 8, 1]))     # 1
print(max([5, 2, 8, 1]))     # 8

# sorted() - ordenar
print(sorted([5, 2, 8, 1]))  # [1, 2, 5, 8]

# zip() - combinar listas
nombres = ["Ana", "Luis", "Pedro"]
edades = [25, 30, 35]
combinado = list(zip(nombres, edades))
# [('Ana', 25), ('Luis', 30), ('Pedro', 35)]

# map() - aplicar funcion a cada elemento
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x**2, numeros))

# filter() - filtrar elementos
pares = list(filter(lambda x: x % 2 == 0, numeros))

# ============================================
# 15. LAMBDA (FUNCIONES ANONIMAS)
# ============================================

# Funcion lambda simple
doble = lambda x: x * 2
print(doble(5))  # 10

# Lambda con multiples parametros
sumar = lambda a, b: a + b
print(sumar(3, 4))  # 7

# Usar con sorted
personas = [
    {"nombre": "Ana", "edad": 30},
    {"nombre": "Luis", "edad": 25},
    {"nombre": "Pedro", "edad": 35}
]
ordenado = sorted(personas, key=lambda p: p["edad"])

# ============================================
# EJEMPLO PRACTICO FINAL
# ============================================

def calculadora():
    print("\n=== CALCULADORA SIMPLE ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    # opcion = int(input("Elige una opcion: "))
    # num1 = float(input("Primer numero: "))
    # num2 = float(input("Segundo numero: "))

    opcion = 1  # Ejemplo
    num1 = 10
    num2 = 5

    if opcion == 1:
        resultado = num1 + num2
        print(f"Resultado: {resultado}")
    elif opcion == 2:
        resultado = num1 - num2
        print(f"Resultado: {resultado}")
    elif opcion == 3:
        resultado = num1 * num2
        print(f"Resultado: {resultado}")
    elif opcion == 4:
        if num2 != 0:
            resultado = num1 / num2
            print(f"Resultado: {resultado}")
        else:
            print("Error: No se puede dividir por cero")
    else:
        print("Opcion no valida")

# Descomentar para ejecutar
# calculadora()

print("\nApuntes basicos de Python completados!")
