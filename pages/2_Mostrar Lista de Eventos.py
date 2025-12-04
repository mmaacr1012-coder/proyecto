import datetime as dt
import streamlit as st
import json

with open("data.json","r") as file:
    data = json.load(file)
st.write(data)