from datetime import datetime, timedelta, time
import json
import streamlit as st

def valid_date(sd,ed):
    if sd >= ed: return False
    return True
def user_resource_valid(lista):
    crash = None
    for x in lista:
        if x in st.session_state.data["user_restrictions"]["exclusions"]:
            for y in st.session_state.data["user_restrictions"]["exclusions"][x]:
                if y in lista:
                    crash = f"Los recursos {x} y {y} no pueden usarse simultaneamente"
                    return (False,crash)
        if x in st.session_state.data["user_restrictions"]["inclusions"]:
            for y in st.session_state.data["user_restrictions"]["inclusions"][x]:
                if y not in lista:
                    crash = f"Los recursos {x} y {y} deben usarse simultaneamente"
                    return (False,crash)
    return (True,)
def resource_restriction_valid(lista):
    crash = None
    if "Piloto" in lista and "Arbitro" in lista:
        crash = "El piloto y el Arbitro no pueden estar juntos (se llevan mal)"
        return (False,crash)
    elif("Pelota de futbol" in lista or "Pelota de tennis" in lista) and "Protectores" in lista:
        crash = "No puedes utilizar pelotas con Protectores (estos dificultan la movilidad)"
        return (False,crash)
    elif("Skate" in lista or "Avion" in lista) and "Centro de Computacion" in lista:
        crash = "No puedes entrar con medios de transportes al Centro de Computacion"
        return (False,crash)
    elif"Informatico"  in lista and ("Pelota de tenis" in lista or "Pelota de futbol" in lista or "Skate" in lista):
        crash = "Al Informatico no le gustan las actividades fisicas"
        return (False,crash)
    elif("Centro de Computacion" in lista) and ("Informatico" not in lista):
        crash = "No se puede utilizar el Centro de Computacion sin el Informatico"
        return (False,crash)
    elif "Arbitro" in lista and "Pelota de futbol" not in lista and "Pelota de tenis" not in lista:
        crash = "El Arbitro solo asiste a los eventos donde se lleven pelotas"
        return (False,crash)
    elif("Avion" in lista) and ("Piloto" not in lista):
        crash = "El piloto debe manejar el Avion"
        return (False,crash)
    elif("Avion" in lista) and ("Paracaidas" not in lista):
        crash = "No se puede utilizar el Avion sin llevar paracaidas"
        return (False,crash)
    elif("Patineta" in lista) and ("Protectores" not in lista):
        crash = "No se puede utilizar la patineta sin proteccion"
        return (False,crash)
    else: return (True,)
    
def resource_worktime_valid(lista,sd,ed):
    crash = None
    for x in lista:
        for y in st.session_state.data["recursos"]:
            if y["name"] == x:
                if time.fromisoformat(y["open"]) > sd or time.fromisoformat(y["close"]) < ed:
                    if x == "Arbitro" or x == "Piloto" or x == "Informatico":
                        crash = f"El {x} solo trabaja de {y["open"][:5]} a {y["close"][:5]}"
                    else: crash = f"El recurso {x} solo se puede usar de {y["open"][:5]} a {y["close"][:5]}"
                    return (False,crash)
    return (True,)
def coinciden(x,sd,ed):
        if datetime.fromisoformat(x["Starts"]) >= sd and datetime.fromisoformat(x["Ends"]) <= ed:
            return True
        elif datetime.fromisoformat(x["Starts"]) <= ed  and datetime.fromisoformat(x["Ends"]) >= ed:
            return True
        elif datetime.fromisoformat(x["Starts"]) <= sd and datetime.fromisoformat(x["Ends"]) >= sd:
            return True
        return False

if "flag" not in st.session_state:
    st.session_state.flag = (False,)
    
def resource_copies_valid(lista,sd,ed):
    for x in lista:
        in_use = 0
        for recurso in st.session_state.data["recursos"]:
            if recurso["name"] == x: cap = recurso["amount"]
        for y in st.session_state.data["eventos"]:
            if coinciden(y,sd,ed):
                for z in y["Resources"]:
                    if z == x: in_use += 1
                if in_use == cap:
                    newsd = sd + timedelta(days=1)
                    newed = ed + timedelta(days=1)
                    while not st.session_state.flag[0]:
                        newsd +=  timedelta(days=1)
                        newed +=  timedelta(days=1)
                        st.session_state.flag = resource_copies_valid(lista,newsd,newed)
                        if st.session_state.flag[0]:
                            if x == "Piloto" or x == "Arbitro" or x == "Informatico":
                                crash = f"Todos los {x}s se encuentran ocupados en ese momento, habra uno disponible desde el {newsd} al {newed}"
                            else: crash = f"Todas las copias del recurso {x} se encuentran en uso en ese momento, estara disponible desde el {newsd} al {newed}"
                            st.session_state.flag = (False,)
                            return (False,crash)
    return(True,)
def load_event():
    if st.session_state.data["eventos"] != st.session_state.backup:
        st.session_state.data["eventos"] = st.session_state.backup
    else: st.warning("Los eventos ya han sido cargados")
def save_event(x):
    with open("data.json","w") as file:
        json.dump(x,file, indent = 4)