import datetime as dt
import streamlit as st
import json
from page_core import load_event

with open("data.json","r") as file:
    if "data" not in st.session_state:
        st.session_state.data = json.load(file)
if "backup" not in st.session_state:
    st.session_state.backup = st.session_state.data["eventos"]
    st.session_state.data["eventos"] = []
    
col1,col2 = st.columns(2)
with col1:
    if st.button(label="Ir a Agregar Evento"):
        st.switch_page("pages/1_Agregar Evento.py")
with col2:
    if st.button("Cargar Eventos"):
        load_event()
if st.session_state.data["eventos"] == []:
    st.info("No hay ningun evento, crea o carga alguno")
else: st.dataframe(
    st.session_state.data["eventos"],
    column_config={
            "Name": st.column_config.Column(
            "Nombre",
        ),        
            "Starts": st.column_config.DatetimeColumn(
            "Inicio",
            format="DD/MM/YYYY HH:mm"
        ),        
            "Ends": st.column_config.DatetimeColumn(
            "Fin",
            format="DD/MM/YYYY HH:mm"
        ),
            "Resources": st.column_config.Column(
            "Recursos",
        ),
    },
    row_height=50)