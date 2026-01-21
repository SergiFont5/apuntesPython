class ExempleLlistes:
    def mostrar(self):
        # Crear una lista
        frutas = ["manzana", "banana", "cereza"]
        
        # Acceder a elementos
        primera_fruta = frutas[0]
        print("Primera fruta:", primera_fruta)
        
        # Agregar elementos
        frutas.append("naranja")
        print("Frutas despues de agregar naranja:", frutas)
        
        # Eliminar elementos
        frutas.remove("banana")
        print("Frutas despues de eliminar banana:", frutas)
        
        # Recorrer la lista
        print("Recorriendo la lista de frutas:")
        for fruta in frutas:
            print(fruta)
        
        # Longitud de la lista
        longitud = len(frutas)
        print("Longitud de la lista de frutas:", longitud)