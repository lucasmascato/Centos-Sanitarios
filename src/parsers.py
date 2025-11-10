def parsea_booleano(cadena: str)->bool:
    cadena = cadena.lower().strip()
    valores_verdaderos = ['true', 'yes', 'si', '1', 'verdadero']
    valores_falsos = ['false', 'no', '0', 'falso']
    
    if cadena in valores_verdaderos:
        return True
    elif cadena in valores_falsos:
        return False
    else:
        raise ValueError(f"No se puede convertir '{cadena}' a un valor booleano")
