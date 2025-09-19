import streamlit as st
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
import pickle
import urllib


label_encode_gender =  pickle.load(urllib.request.urlopen("https://drive.google.com/file/d/1--Y--cWxzdgpVIUbh1lgMiJT5nPBEt4g/view?usp=sharing"))

print(type(label_encode_gender))
"""with open("label_encoder_gender.pkl" , "rb") as file:
    label_encode = pickle.load(file)


with open("one_hot_encoder_geo.pkl", "rb") as file:
    one_hot_encoder_geo = pickel.load(file)

with open("scaler.pkl", 'rb') as file:
    scaler = pickle.load(file)"""

