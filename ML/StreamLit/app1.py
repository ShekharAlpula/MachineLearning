import pandas as pd
import numpy as np
import streamlit as st

st.title("Welcome to Streamlit page")

st.write("THis is a streamlit write")

df = pd.DataFrame({
    "Column1" : [1,2,3,4,5],
    "Column2" : [10, 20, 30, 40, 50]
})
st.write("DataFrame :")
st.write(df)

## Chat Diagram
chart_data = pd.DataFrame(
    np.random.randn(20, 3), columns=['a', 'b', 'c']
)

st.line_chart(chart_data)