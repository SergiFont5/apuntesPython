from carnivor import Carnivor
from hervivor import Hervivor
#shay herencia multiple
class Omnivor(Hervivor,Carnivor):
    def __init__(self, nom_animal="Nom per defecte"):
        self.nom=nom_animal
        self.pes=0
        self.animals_menjats=0
        self.plantes_menjades=0
        
    def dadesOmnivor (self):
        print(f"Sóc un omnívor anomenat {self.nom}, he menjat {self.animals_menjats} animals i {self.plantes_menjades} plantes.")

    def menjar(self):
        super().menjar() # llama al primero heredado
        Carnivor.menjar(self)