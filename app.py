import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression

hours = np.array([[1],[2],[3],[4],[5],[6],[7],[8]])
marks = np.array([35,42,50,55,65,70,78,85])
model = LinearRegression().fit(hours, marks)

st.title("Khansa's Student Marks Predictor")
h = st.slider("Study hours", 0.0, 10.0, 4.0)
pred = min(100.0, float(model.predict([[h]])[0]))
st.success(f"Predicted marks: {pred:.1f}")
