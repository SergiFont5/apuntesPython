'''
sonda con método, elemento a guardar como parámetro.
elementos: C, H, O, N. P, S.

al sondear un elemento y guardarlo, no se quieren duplicados.
también se debe guardar la latitud y longitud.

comprobar que elementos hay encontrados. Si se encuentra al menos uno de cada,
mensaje de altas probabilidades de vida.
'''

from sonda import Sonda
from elementos import Elementos

elem = Elementos()
sonda = Sonda(elem.elementos)
sonda.registrar_elemento("C", 1, 2)
sonda.registrar_elemento("C", 1, 2)
sonda.registrar_elemento("H", 1, 2)
sonda.registrar_elemento("C", 1, 3)
sonda.registrar_elemento("H", 3, 4)
sonda.registrar_elemento("O", 5, 6)
sonda.registrar_elemento("N", 7, 8)
sonda.registrar_elemento("P", 9, 10)
# sonda.registrar_elemento("S", 11, 12)