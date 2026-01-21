class ExempleVariables:
    def mostrar(self):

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
        print(f"Si : {precio + temperatura}")