from typing import NamedTuple
from coordenadas import *
import csv

from parsers import *

CentroSanitario = NamedTuple('CentroSanitario',
                             [('nombre',str),
                              ('localidad',str), 
                              ('ubicacion',Coordenadas),
                              ('estado',str),
                              ('num_camas', int), 
                              ('acceso_discapacitados', bool), 
                              ('tiene_uci',bool)
                              ])

def leer_centros(fichero:str)->list[CentroSanitario]:
    with open(fichero, encoding='utf-8') as f:
        lector = csv.reader(f,delimiter=';')
        next(lector)
        centros = []
        for nombre, localidad, latitud, longitud, estado, num_camas, acceso_discapacitados, tiene_uci in lector:
            nombre = nombre.strip()
            localidad = localidad.strip()
            ubicacion = Coordenadas(float(latitud), float(longitud))
            num_camas = int(num_camas)
            acceso_discapacitados = parsea_booleano(acceso_discapacitados)
            tiene_uci = parsea_booleano(tiene_uci)
            centros.append(CentroSanitario(nombre, localidad, ubicacion, estado, num_camas, acceso_discapacitados, tiene_uci))
        return centros

def calcular_total_camas_centros_accesibles(centros):
    total_camas = []
    for i in range(len(centros)):
        if centros[i].acceso_discapacitados is True:
           total_camas.append(centros[i].num_camas)
    suma = sum(total_camas) 
    return suma 

def obtener_centros_con_uci_cercanos_a(centros: list[CentroSanitario], punto:Coordenadas, umbral):
    res = [(centro.nombre, centro.localidad, centro.ubicación) for ]