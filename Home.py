import streamlit as st
import json
with open("data.json","r") as file:
    if "data" not in st.session_state:
        st.session_state.data = json.load(file)
if "backup" not in st.session_state:
    st.session_state.backup = st.session_state.data["eventos"]
    st.session_state.data["eventos"] = []
# Introduccion
st.title("Bienvenido al Gestor de Eventos")
st.write("Aqui podras gestionar las distintas actividades del Centro Recreativo")
st.write("Puedes acceder a las opciones desde la barra de la izquierda")
st.write("Agregar Eventos: te permite  cargar y/o añadir eventos a la base de datos, es la funcion principal de la aplicacion")
st.write("Lista de Eventos: Muestra todos los eventos cargados en la aplicacion actualmente")
st.write("Recursos: Muestra todos los recursos disponibles asi como sus caracteristicas indivuales")