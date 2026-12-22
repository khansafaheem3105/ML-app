import streamlit as st
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Marks Predictor", page_icon="🎓", layout="centered")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #fff0f6 0%, #eef0ff 100%);}
.hero {text-align:center; padding:28px; border-radius:22px; color:white;
       background:linear-gradient(120deg, #e75480, #8e6cef);
       box-shadow:0 10px 30px rgba(142,108,239,.35);}
.hero h1 {color:white; margin:0; font-size:2.1rem;}
.card {text-align:center; background:white; border-radius:22px; padding:22px;
       margin:18px 0; box-shadow:0 8px 24px rgba(0,0,0,.08); color:#333;}
.score {font-size:4rem; font-weight:800; color:#e75480;}
</style>
""", unsafe_allow_html=True)

# demo data
rng = np.random.default_rng(42)
X = np.column_stack([rng.uniform(0, 10, 300), rng.uniform(3, 10, 300), rng.uniform(40, 100, 300)])
y = np.clip(5 + 5*X[:, 0] + 1.5*X[:, 1] + 0.3*X[:, 2] + rng.normal(0, 3, 300), 0, 100)
model = LinearRegression().fit(X, y)

def predict(rows):
    return np.clip(model.predict(rows), 0, 100)

st.markdown('<div class="hero"><h1>🎓 Student Marks Predictor</h1>by Khansa · ML + Docker + AWS</div>', unsafe_allow_html=True)
st.write("")

hours = st.slider("📚 Study hours per day", 0.0, 10.0, 4.0, 0.5)
sleep = st.slider("😴 Sleep hours", 3.0, 10.0, 7.0, 0.5)
attendance = st.slider("🏫 Attendance %", 40, 100, 75)

score = float(predict([[hours, sleep, attendance]])[0])
if score >= 80:
    msg = "🌟 Excellent!"
elif score >= 60:
    msg = "👍 Good, keep going!"
else:
    msg = "💪 You can do better!"

st.markdown(f'<div class="card">Predicted marks<div class="score">{score:.0f}%</div>{msg}</div>', unsafe_allow_html=True)
st.progress(int(score))

st.subheader("📈 Study hours vs marks")
h = np.arange(0, 10.5, 0.5)
line = predict([[i, sleep, attendance] for i in h])
st.line_chart(pd.DataFrame({"Study hours": h, "Marks": line}), x="Study hours", y="Marks", color="#e75480")
st.caption("Model: Linear Regression, trained on demo data")
