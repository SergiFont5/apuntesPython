# main.py

from animal import Animal

# Creación de instancias de la clase Animal
animal1 = Animal()
animal2 = Animal("Leo")  # Asignando un nombre a animal2
animal2.adorn_text = "\n\n*********************"

# Imprimir el adorn_text de animal1
print(animal1.adorn_text)

# Imprimir el nombre de animal2
print(animal2.nom)

# Imprimir el resultado del método menjar de animal2
print(animal2.menjar())
from carnivor import Carnivor
tigre = Carnivor("Santi")
tigre.menjar()
tigre.getPes()

