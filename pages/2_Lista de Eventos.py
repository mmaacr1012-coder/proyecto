import datetime as dt
import streamlit as st
import json
from page_core import load_event

col1,col2 = st.columns(2)
with col1:
    if st.button(label="Ir a Agregar Evento"):
        st.switch_page("pages/1_Agregar Evento.py")
with col2:
    if st.button("Cargar Eventos"):
        load_event()
if st.session_state.data["eventos"] == []:
    st.info("No hay ningun evento, crea o carga alguno")
else: st.dataframe(st.session_state.data["eventos"],row_height=50)