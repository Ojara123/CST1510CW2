import streamlit as st
import plotly.express as px
from database import DatabaseManager
from ai_helper import ask_ai

db = DatabaseManager()

if not st.session_state.get("logged_in"):
    st.error("Please login first.")
    st.stop()

st.title("🖥 IT Operations Dashboard")

df = db.read("it_tickets")
st.dataframe(df)

# ---- Visualization: Staff Delay ----
fig = px.bar(df, x="staff", y="status", title="Tickets per Staff Member")
st.plotly_chart(fig)

# ---- AI Insight ----
q = st.text_input("Ask AI about IT performance:")
if q:
    st.write(ask_ai(q))
