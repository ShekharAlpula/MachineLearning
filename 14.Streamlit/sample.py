import streamlit as st
import pandas as pd
import numpy as np
import random

st.title("THis is the header")

st.write("this is the text sent to streamlit")

##Display a Data frame
df = pd.DataFrame(
    {
        'first_column' : [1,2,3,4],
        'second_column' : [10,20,30,40]
    }
)
st.write("Here is my Data frame")
st.write(df)

chat_data=pd.DataFrame(
    np.random.randn(20,3), columns=['a', 'b', 'c']
)
st.write("Here is my Chart data")
st.line_chart(chat_data)