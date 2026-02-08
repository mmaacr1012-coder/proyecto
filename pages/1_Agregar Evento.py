import datetime as dt
import streamlit as st
import json
from page_core import resource_restriction_valid,valid_date,save_event,load_event,resource_worktime_valid,resource_copies_valid,user_resource_valid

with open("data.json","r") as file:
    if "data" not in st.session_state:
        st.session_state.data = json.load(file)
if "backup" not in st.session_state:
    st.session_state.backup = st.session_state.data["eventos"]
    st.session_state.data["eventos"] = []
if "flag" not in st.session_state:
    st.session_state.flag = (False,)
        
resources = [x["name"] for x in st.session_state.data["recursos"]]

st.title("Agregar Evento")  
st.header("Nombre del evento")

col1, col2 = st.columns([0.7,0.3])
with col1:
    st.info("Si carga perdera los eventos no guardados")
with col2:
    if st.button("Cargar eventos"):
        load_event()
name = st.text_input("Escriba el nombre aqui")
startdate = None
if name and len(name.strip()) > 0:
    col1,col2 = st.columns([0.6,0.4])
    with col1:
        startday = st.date_input(
                "Seleccione la fecha de inicio:",
                "today","today",format="DD/MM/YYYY"
            )
        endday = st.date_input("Seleccione la fecha de finalizacion:",
                startday,startday,format="DD/MM/YYYY")    
    with col2:
        starttime = st.time_input("hi",value="now",label_visibility="hidden")
        et = dt.datetime(2025,3,2,0,0)
        et = dt.datetime.combine(et, starttime)
        et = (et + dt.timedelta(minutes=30)).time()
        endtime = st.time_input("hf",et,label_visibility="hidden")
        
    startdate = dt.datetime.combine(startday,starttime)
    enddate = dt.datetime.combine(endday,endtime)

if startdate != None and not valid_date(startdate,enddate):
    st.warning("Fecha invalida")
elif(startdate != None):
    selection = st.pills("Recursos",options=resources,selection_mode="multi",)
    st.write(selection)

    verification1 = resource_restriction_valid(selection)
    user_rverification = user_resource_valid(selection)
    verification2 = resource_worktime_valid(selection,starttime,endtime)
    verification3 = resource_copies_valid(selection,startdate,enddate)
    
    if not verification1[0] or not user_rverification[0]:
        if not verification1[0]:
            st.warning(verification1[1])
        else: st.warning(user_rverification[1])
    elif not verification2[0]:
        st.warning(f"{verification2[1]}, para saber mas vaya a la seccion Recursos")
    elif not verification3[0]:
        st.warning(f"{verification3[1]}, para saber mas vaya a Lista de Eventos")
    elif selection:
        if st.button("Guardar"):
            x = {
                "Name": name,
                "Starts": startdate.isoformat(),
                "Ends": enddate.isoformat(),
                "Resources": selection
            }
            if x not in st.session_state.data["eventos"]:
                st.session_state.data["eventos"].append(x)
                st.session_state.backup = st.session_state.data["eventos"]
                save_event(st.session_state.data)
                st.success("Evento guardado correctamente")
            else: st.warning("El evento ya existe")