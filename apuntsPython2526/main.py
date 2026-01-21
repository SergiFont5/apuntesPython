from ExempleVariables import ExempleVariables
from ExempleCondicionals import ExempleCondicionals
from EntradaDatos import ExempleEntradaDatos
from ExempleLlistes import ExempleLlistes
from ExempleComprensions import ExempleComprensions
from EjemploLambda import EjemploLambda

# objVariables = ExempleVariables()
# objVariables.mostrar()

# objCondicionals = ExempleCondicionals()
# objCondicionals.mostrar()

# objEntrada = ExempleEntradaDatos()
# nota = float(objEntrada.mostrar("Ingresa una nota: "))
# calificacion = objCondicionals.ExempleNotesAlumnat(nota)
# print(f"La calificacion es: {calificacion}")


# dia = int(objEntrada.mostrar("Ingresa un numero de dia (1-7): "))
# nombre_dia = objCondicionals.ExempleSwitchCase(dia)
# print(f"El día correspondiente es: {nombre_dia}")

# objLlistes = ExempleLlistes()
# objLlistes.mostrar()


# def identificar_animal():
#     peus = int(input("Quants peus té l'animal? "))

#     if peus == 2:
#         vola = input("Té ales? ").lower()
#         if vola == "si":
#             animal = "Ocell"
#         else:
#             animal = "Humà"
#     elif peus > 4:
#         animal = "Insecte"
#     elif peus == 4:
#         escames = input("Té escames? ").lower()
#         if escames == "si":
#             animal = "Rèptil"
#         else:
#             animal = "Mamífer"
#     else:
#         animal = "Desconegut"

#     print(f"Resultat: {animal}")

#     pes = float(input("Quant pesa l'animal? "))
#     pes_per_peu = pes / peus
#     print(f"El pes per metre de l'animal és {pes_per_peu}. On 'x' és el pes que hi ha a cada peu de l'animal")


# identificar_animal()

# objComprensiones = ExempleComprensions()
# objComprensiones.EjemploRellenarLista()
# objComprensiones.EjemploListaNumerosCuadrados(6)

objLambda = EjemploLambda()
print(objLambda.EjemploSumarLambda(2, 5))