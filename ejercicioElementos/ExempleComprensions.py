class ExempleComprensions:


    # Se puede usar para crear listas, diccionarios o otros en una sola linea de código
    # [exp for element in iterable if condicion] if es opcional

    # self 
    def EjemploRellenarLista(self):
        lista_enteros = []
        for i in range(6):
            lista_enteros.append(i)
        print(lista_enteros)
        print(range(6)[3])

        print([num for num in range(6) if i % 2 == 0])  # [0, 2, 4]
    
    def EjemploListaNumerosCuadrados(self, num_max: int = 4):
        listaNumeros = []
        for i in range(num_max):
            listaNumeros.append(i**2)
        print(listaNumeros)

        print([num**2 for num in range(num_max)])
        
    def EjemploListaParametro(self, lista_recibida):
        print([num for num in lista_recibida if num > 0])