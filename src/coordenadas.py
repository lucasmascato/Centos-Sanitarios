from coordenadas import *
from typing import NamedT
from math import *
Coordenadas = NamedTuple('Coordenadas', [('latitud',float), ('longitud', float)])

def calcular_distancia(coordenadas1, coordenadas2):
    distancia = math.sqrt((int(coordenadas1[0])-int(coordenadas2[0]))**2 + \
                 (int(coordenadas1[1])-int(coordenadas2[1]))**2)
    return distancia

def calcular_media_coordenadas(coordenadas):
    for i in range(len(coordenadas)):
        latitud = sum(coordenadas[i][0])
        altitud = sum(coordenadas[i][1])
        media_coordenadas = (latitud/len(coordenadas), altitud/len(coordenadas))
    return media_coordenadas
