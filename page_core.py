from datetime import datetime, timedelta
import json
import sys
import os
directorio_src = os.path.join(os.path.dirname(__file__), 'proyecto')
sys.path.append(directorio_src)
with open("data.json","r") as file:
    data = json.load(file)
recursos = data["recursos"]
crash = None
def rvalido(lista):
    if "Piloto" in lista and "Arbitro" in lista:
        crash = "El piloto y el Arbitro no pueden estar juntos (se llevan mal)"
        return (False,crash)
    elif("Pelota de futbol" in lista or "Pelota de tennis" in lista) and "Protectores" in lista:
        crash = "No puedes utilizar pelotas con Protectores (estos dificultan la movilidad)"
        return (False,crash)
    elif("Skate" in lista or "Avion" in lista) and "Centro de Computacion" in lista:
        crash = "No puedes entrar con medios de transportes al Centro de Computacion"
        return (False,crash)
    elif"Informatico"  in lista and ("Pelota de tennis" in lista or "Pelota de futbol" in lista or "Skate" in lista):
        crash = "Al Informatico no le gustan las actividades fisicas"
        return (False,crash)
    elif("Centro de Computacion" in lista) and ("Informatico" not in lista):
        crash = "No se puede utilizar el Centro de Computacion sin el Informatico"
        return (False,crash)
    elif "Arbitro" in lista and "Pelota de futbol" not in lista and "Pelota de tenis" not in lista:
        crash = "El Arbitro solo asiste a los eventos donde se lleven pelotas"
        return (False,crash)
    elif("Avion" in lista) and ("piloto" not in lista):
        crash = "El piloto debe manejar el Avion"
        return (False,crash)
    elif("Avion" in lista) and ("paracaidas" not in lista):
        crash = "No se puede utilizar el Avion sin llevar paracaidas"
        return (False,crash)
    elif("Skate" in lista) and ("Protectores" not in lista):
        crash = "No se puede utilizar el Skate sin proteccion"
        return (False,crash)
    else: return (True,)

def validdate(hi,hf):
    if hf < hi: return False
    return True