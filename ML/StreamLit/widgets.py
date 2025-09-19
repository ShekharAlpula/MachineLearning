import streamlit as st
import pandas as pd

st.title("Streamlit Widget")
name = st.text_input("Enter Your name: ")
## min , max and default
age = st.slider("Select your age : ", 0, 100, 25)
st.write(f"Your age {age}")

options = ["CPP", "Python", "Java", "Perl", "Java Script"]
choice = st.selectbox("Select Your option", options)
st.write(f"You have selected the option : {choice}")
if name :
    st.write(f"Hello {name}, Welcome to Streamlit World")

data = pd.DataFrame({
    "Name" :["John", "Jane", "Jake", "Jill"],
    "Age" : [28, 24, 35, 43],
    "City" : ["BLR", "HYD", "DEL", "MUM"]
})

data.to_csv("SampleData.csv")

uploaded_file = st.file_uploader("Choose a file ", type='csv')
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)

