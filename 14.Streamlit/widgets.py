import streamlit as st
import pandas as pd

name=st.text_input("Enter yout name")

if name:
    st.write(f"Hello {name}")



age=st.slider("Select your age: ",1,100,25)
st.write(f"your age: {age}")


options=["Select", "Java", "Python", "C++", "JavaScript"]
choice=st.selectbox("Chioose your options", options)

st.write(f"you have selected {choice}")


data= {
    "name" : ["Jhone", "Jake", "Jill"],
    "Age" : [24, 32, 28],
    "City" : ["Washington DC", "New York", "Chicago"]
}

df = pd.DataFrame(data)
st.write(df)