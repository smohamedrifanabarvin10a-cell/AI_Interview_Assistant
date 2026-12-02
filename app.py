import streamlit as st
from groq import Groq
st.set_page_config(page_title="Ai_Interview_Assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Rifana")
role=st.selectbox("Job role",["Python developer", "Java developer", "Data Analyst", "Full stack Developer"])
