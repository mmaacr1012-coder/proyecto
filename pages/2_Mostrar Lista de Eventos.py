import datetime as dt
import streamlit as st
import json

with open("data.json","r") as file:
    if "data" not in st.session_state:
        st.session_state.data = json.load(file)
st.write(st.session_state.data)