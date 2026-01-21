from animal import Animal


class Carnivor(Animal):
    
    def __init__(self,nom_animal="Nom per defecte"):
        super().__init__(nom_animal)
        self.animals_menjats=0
        
    def menjar(self):
        super().menjar()
        self.animals_menjats+=1
        print(f"Ha menjat {self.animals_menjats} animals")
        