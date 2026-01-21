class Sonda:
    def __init__(self, elementos_requeridos: set[str]):
        self.elementos: dict[str, set[tuple[int, int]]] = {}
        self.elementos_requeridos = elementos_requeridos


    def registrar_elemento(self, elemento: str, latitud: int, longitud: int):
        # if elemento in self.elementos:
        #     self.elementos[elemento].add((latitud, longitud))
        # else:
        #     self.elementos[elemento] = {(latitud, longitud)}
        self.elementos.setdefault(elemento, set()).add((latitud, longitud))
        self.mostrar_estado()
        if all(e in self.elementos for e in self.elementos_requeridos):
            print("Altas probabilidades de vida")

    def mostrar_estado(self):
        print(self.elementos)

