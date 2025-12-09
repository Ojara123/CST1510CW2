import streamlit as st
import plotly.express as px
from database import DatabaseManager
from ai_helper import ask_ai

db = DatabaseManager()

if not st.session_state.get("logged_in"):
    st.error("Please login first.")
    st.stop()

st.title("🛡 Cybersecurity Dashboard")

df = db.read("cyber_incidents")
st.dataframe(df)

# ---- Visualization: Phishing Trend ----
phish = df[df["category"] == "Phishing"]
fig = px.histogram(phish, x="reported_date", title="Phishing Spike Over Time")
st.plotly_chart(fig)

# ---- AI Assistant ----
user_q = st.text_input("Ask AI for Cyber Advice:")
if user_q:
    st.write(ask_ai(user_q))
