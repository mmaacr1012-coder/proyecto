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
if st.button("Cargar Eventos"):
    load_event()
st.write(st.session_state.data["eventos"])