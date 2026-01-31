import streamlit as st
import datetime as dt
from page_core import valid_date,save_event
import json

with open("data.json","r") as file:
    if "data" not in st.session_state:
        st.session_state.data = json.load(file)
        
@st.dialog("Agregar recurso")
def Add_resource():
    flag = True
    resources = [x["name"] for x in st.session_state.data["recursos"]]
    name = st.text_input("Nombre")
    col1,col2 = st.columns(2)
    with col1:
        open = st.time_input("Apertura",value="now")
    with col2:
        et = dt.datetime(2025,3,2,0,0)
        et = dt.datetime.combine(et, open)
        et = (et + dt.timedelta(minutes=30)).time()
        close = st.time_input("Cerrada",value=et)
    amount = st.number_input("Cantidad",1,value=1,step=1)
    exclusions = st.multiselect("Exclusiones (opcional)",resources,None)
    inclusions = st.multiselect("Inclusiones (opcional)",resources,None)
    for x in exclusions:
        if x in inclusions: flag = False
    if name and len(name.strip()) > 0 and valid_date(open,close) and type(amount) == int and flag:
        if st.button("Guardar"):
            x = {
                "name": name,
                "open": open.isoformat(),
                "close": close.isoformat(),
                "amount": amount
            }
            if x not in st.session_state.data["recursos"]:
                st.session_state.data["recursos"].append(x)
                st.session_state.data["user_restrictions"]["exclusions"][name] = exclusions
                st.session_state.data["user_restrictions"]["inclusions"][name] = inclusions
                save_event(st.session_state.data)
                st.success("Recurso creado con exito")
                st.rerun()
            else: st.warning("El recurso ya existe")
if st.button("Agregar Recurso"):
    Add_resource()
st.dataframe(
    st.session_state.data["recursos"],
        column_config={
            "name": st.column_config.Column(
            "Nombre",
        ),        
            "open": st.column_config.Column(
            "Abre",
        ),        
            "close": st.column_config.Column(
            "Cierra",
        ),
            "amount": st.column_config.Column(
            "Cantidad",
        ),
    },
    row_height=50)