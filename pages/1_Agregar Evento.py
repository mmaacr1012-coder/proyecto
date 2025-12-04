import datetime as dt
import streamlit as st
import json
from page_core import rvalido,validdate

with open("data.json","r") as file:
    data = json.load(file)
resources = []
for x in data["recursos"]:
    resources.append(x["name"])    
st.title("Agregar Evento")
st.header("Nombre del evento")

name = st.text_input(
    "Escriba el nombre aqui",
)
startdate = None
if name and len(name.strip()) > 0:
    col1,col2 = st.columns([0.7,0.3])
    with col1:
        startday = st.date_input(
                "Seleccione la fecha de inicio:",
                "today","today",format="DD/MM/YYYY"
            )
        endday = st.date_input("Seleccione la fecha de finalizacion:",
                startday,startday,format="DD/MM/YYYY")    
    with col2:
        starttime = st.time_input("hi",value="now",label_visibility="hidden")
        endtime = st.time_input("hf","now",label_visibility="hidden")
    
    startdate = dt.datetime.combine(startday,starttime)
    enddate = dt.datetime.combine(endday,endtime)
if(startdate != None):
    
    selection = st.pills("Recursos",options=resources,selection_mode="multi",)
    st.write(selection)

    verification = rvalido(selection)
    if not verification[0]:
        st.write(verification[1])
    elif selection:
        x = {
        "name": name,
        "Sd": startdate.isoformat(),
        "Ed": enddate.isoformat(),
        "resources": selection
        }
        with open("data.json","w") as file:
            if x not in data["eventos"]: 
                data["eventos"].append(x)
                Save = st.button("Guardar",on_click=json.dump(data,file,indent=4))
                if Save: st.success("Evento guardado correctamente")
                x = None
            else: st.warning("El evento ya existe")