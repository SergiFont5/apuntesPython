# Ejemplo de Diccionarios en Python

# 1. CREAR DICCIONARIOS
print("=== CREACIÓN DE DICCIONARIOS ===")

# Diccionario vacío
diccionario_vacio = {}
print(f"Diccionario vacío: {diccionario_vacio}")

# Diccionario con datos
estudiante = {
    "nombre": "Ana García",
    "edad": 20,
    "carrera": "Ingeniería Informática",
    "notas": [8.5, 9.0, 7.5],
    "aprobado": True
}
print(f"Estudiante: {estudiante}")


# 2. ACCEDER A ELEMENTOS
print("\n=== ACCEDER A ELEMENTOS ===")
print(f"Nombre: {estudiante['nombre']}")
print(f"Edad: {estudiante['edad']}")
print(f"Primera nota: {estudiante['notas'][0]}")

# Acceso seguro con get() - no da error si la clave no existe
print(f"Email: {estudiante.get('email', 'No disponible')}")


# 3. AÑADIR Y MODIFICAR ELEMENTOS
print("\n=== AÑADIR Y MODIFICAR ===")
estudiante["email"] = "ana@example.com"  # Añadir nuevo elemento
estudiante["edad"] = 21  # Modificar elemento existente
print(f"Estudiante actualizado: {estudiante}")


# 4. ELIMINAR ELEMENTOS
print("\n=== ELIMINAR ELEMENTOS ===")
del estudiante["aprobado"]  # Eliminar con del
print(f"Después de del: {estudiante}")

nota_eliminada = estudiante.pop("notas")  # Eliminar y obtener el valor
print(f"Notas eliminadas: {nota_eliminada}")
print(f"Diccionario sin notas: {estudiante}")


# 5. MÉTODOS IMPORTANTES
print("\n=== MÉTODOS DE DICCIONARIOS ===")

producto = {
    "nombre": "Laptop",
    "precio": 899.99,
    "stock": 15,
    "marca": "TechBrand"
}

# keys() - obtener todas las claves
print(f"Claves: {list(producto.keys())}")

# values() - obtener todos los valores
print(f"Valores: {list(producto.values())}")

# items() - obtener pares clave-valor
print(f"Items: {list(producto.items())}")

# len() - cantidad de elementos
print(f"Cantidad de elementos: {len(producto)}")

# in - verificar si existe una clave
print(f"¿Existe 'precio'?: {'precio' in producto}")
print(f"¿Existe 'descuento'?: {'descuento' in producto}")


# 6. RECORRER DICCIONARIOS
print("\n=== RECORRER DICCIONARIOS ===")

# Recorrer claves
print("Claves:")
for clave in producto:
    print(f"  - {clave}")

# Recorrer valores
print("\nValores:")
for valor in producto.values():
    print(f"  - {valor}")

# Recorrer claves y valores
print("\nClaves y valores:")
for clave, valor in producto.items():
    print(f"  {clave}: {valor}")


# 7. DICCIONARIOS ANIDADOS
print("\n=== DICCIONARIOS ANIDADOS ===")

empresa = {
    "nombre": "TechCorp",
    "empleados": {
        "001": {"nombre": "Juan Pérez", "puesto": "Developer", "salario": 45000},
        "002": {"nombre": "María López", "puesto": "Designer", "salario": 42000},
        "003": {"nombre": "Carlos Ruiz", "puesto": "Manager", "salario": 55000}
    },
    "departamentos": ["IT", "Marketing", "Ventas"]
}

print(f"Nombre empresa: {empresa['nombre']}")
print(f"Empleado 001: {empresa['empleados']['001']['nombre']}")
print(f"Puesto de María: {empresa['empleados']['002']['puesto']}")


# 8. COMPRENSIÓN DE DICCIONARIOS
print("\n=== COMPRENSIÓN DE DICCIONARIOS ===")

# Crear diccionario de cuadrados
cuadrados = {x: x**2 for x in range(1, 6)}
print(f"Cuadrados: {cuadrados}")

# Filtrar diccionario
notas_clase = {"Ana": 8.5, "Juan": 5.0, "María": 9.0, "Pedro": 4.5, "Laura": 7.0}
aprobados = {nombre: nota for nombre, nota in notas_clase.items() if nota >= 5.0}
print(f"Aprobados: {aprobados}")


# 9. COPIAR DICCIONARIOS
print("\n=== COPIAR DICCIONARIOS ===")

original = {"a": 1, "b": 2, "c": 3}
copia = original.copy()  # Copia superficial
copia["a"] = 100

print(f"Original: {original}")
print(f"Copia: {copia}")


# 10. ACTUALIZAR DICCIONARIOS
print("\n=== ACTUALIZAR DICCIONARIOS ===")

config_base = {"host": "localhost", "port": 8080, "debug": False}
config_nueva = {"port": 3000, "timeout": 30}

config_base.update(config_nueva)  # Combinar diccionarios
print(f"Configuración actualizada: {config_base}")


# 11. EJEMPLO PRÁCTICO: CONTADOR DE PALABRAS
print("\n=== EJEMPLO PRÁCTICO: CONTADOR DE PALABRAS ===")

texto = "python es genial python es fácil python es poderoso"
palabras = texto.split()

contador = {}
for palabra in palabras:
    if palabra in contador:
        contador[palabra] += 1
    else:
        contador[palabra] = 1

print(f"Frecuencia de palabras: {contador}")

# Alternativa con get()
contador2 = {}
for palabra in palabras:
    contador2[palabra] = contador2.get(palabra, 0) + 1

print(f"Frecuencia (con get): {contador2}")


# 12. MÉTODO SETDEFAULT
print("\n=== SETDEFAULT ===")

configuracion = {"tema": "oscuro"}
configuracion.setdefault("idioma", "español")  # Añade si no existe
configuracion.setdefault("tema", "claro")  # No modifica si ya existe

print(f"Configuración: {configuracion}")


print("\n=== FIN DE EJEMPLOS ===")
