from centros import *

centros = leer_centros('data/centrossanitarios.csv')
print(calcular_total_camas_centros_accesibles(centros))
