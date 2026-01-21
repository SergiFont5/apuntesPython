# hervivor.py

from animal import Animal

class Hervivor(Animal):
    def __init__(self, nom_animal="Nom per defecte"):
        super().__init__(nom_animal)
        self.plantes_menjades = 0  # Cambiar el atributo a plantas comidas
        
    def menjar(self):
        super().menjar()
        self.plantes_menjades += 1  # Incrementar el conteo de plantas
        print(f"Ha menjat {self.plantes_menjades} plantes")  # Mensaje actualizado
