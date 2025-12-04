import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng

# Introduccion
st.title("Bienvenido al Gestor de Eventos")
st.write("Aqui podras gestionar las distintas actividades del Centro Recreativo")
st.write("Puedes acceder a las opciones desde la barra de la izquierda")

st.button("Reset", type="primary")
if st.button("Say hello"):
    st.write("Why hello there")
else:
    st.write("Goodbye")

if st.button("Aloha", type="tertiary"):
    st.write("Ciao")
    

df = pd.DataFrame(
    rng(0).standard_normal((50, 20)), columns=("col %d" % i for i in range(20))
)

st.dataframe(df)