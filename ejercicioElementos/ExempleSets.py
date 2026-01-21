class Exemplesets:
    
    '''
    Els sets serveixen per agrupar dades.
    L'ordre no importa i no s'ordenen de cap forma en concret.
    No permeten elements duplicats.
    Es rapid saber si un element està dins d'un set o no.
    Set en anglès significa conjunt.
    '''
    def ExempleSetsBasics(self):
        #crear un set
        conjunt_animals = {"mamífers", "ocell", "peixos", "rèptils"}

        #afegir elements
        conjunt_animals.add("amfibis")

        #en un set no hi ha orden, per tant no podem accedir a un element per la seva posició
        print(f"Elements del set conjunt_animals: {conjunt_animals}")

        #treure elements
        conjunt_animals.remove("peixos")
        print(f"Elements del set conjunt_animals després de treure 'peixos': {conjunt_animals}")

        #treure elements amb discard (no dona error si l'element no existeix)
        conjunt_animals.discard("insectes")  # no existeix, però no dona error
        print(f"Elements del set conjunt_animals després de descartar 'insectes':{conjunt_animals}")

        #definir un set buit
        conjunt_animasl2 = set() #no podem fer conjunt_animals2 = {} perquè això crea un diccionari
        conjunt_animasl2.add("insectes")
        conjunt_animasl2.add("rèptils")
        
        #saber quins elements tenen en comú dos sets
        conjunt_intersection = conjunt_animals.intersection(conjunt_animasl2)
        print(f"Animals comuns en els dos conjunts: {conjunt_intersection}")

        #saber quins elements hi ha en un set però no en l'altre
        conjunt_difference = conjunt_animals.difference(conjunt_animasl2)
        print(f"Animals en el primer conjunt però no en el segon: {conjunt_difference}")

        #saber si un element està dins d'un set
        if "mamífers" in conjunt_animals:
            print("Els mamífers estan dins del conjunt d'animals.")
        else:
            print("Els mamífers no estan dins del conjunt d'animals.")

    def PreguntesSets(self):
        moduls_aprovats = {"Programació", "Bases de Dades", "Sistemes Informàtics", "Anglès"}

        #Afageix el mòdul de IPO 1
        moduls_aprovats.add("IPO 1")

        #Treure el mòdul de sostenibilitat
        moduls_aprovats.discard("Sostenibilitat")

        #comrptovat si està el mòdul de programació
        if "Programació" in moduls_aprovats:
            print("Ha aprovat programació.")
        else:
            print("No ha aprovat programació.")

        print(f"Mòduls aprovats: {moduls_aprovats}")
    def ExerciciEndevinarNumeros(self):
        '''
        1) Demanar al usuari que introdueixi 6 numeros separats per "," entre 0 i 20
        2) Fer que el programa generi 6 numeros aleatoris entre 0 i 20
        3) Informar a l'usuari quins numeros ha encertat
        '''
        import random
        input_numeros = input("Introdueix 6 números entre 0 i 20 separats per comes: ")
        llista_numeros_usuari = input_numeros.split(",")
        set_numeros_usuari = set()
        for numero in llista_numeros_usuari:
            set_numeros_usuari.add(int(numero.strip()))
        set_numeros_aleatoris = set()
        while len(set_numeros_aleatoris) < 6:
            numero_aleatori = random.randint(0, 20)
            set_numeros_aleatoris.add(numero_aleatori)
        print(f"Números generats pel programa: {set_numeros_aleatoris}")
        print(f"Números introduïts per l'usuari: {set_numeros_usuari}")
        numeros_encertats = set_numeros_usuari.intersection(set_numeros_aleatoris)
        print(f"Números encertats: {numeros_encertats}")