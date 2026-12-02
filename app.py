import streamlit as st
from groq import Groq
st.set_page_config(page_title="Ai_Interview_Assist")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Rifana")
role=st.selectbox("Job role",["Python developer", "Java developer", "Data Analyst", "Full stack Developer"])
key=st.secrets("GROQ_API_KEY")
client=Groq(api_key=key)
prompt="Generate 5 interview questions for the role of "+role
if st.button("Generate response"):
  response=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
        "role":"system",
        "content":"you are a 10 Years experienced Technical Interviewer."
    },
        {
            "role":"user",
            "content":prompt
        }],
    temperature=0.7,
    max_tokens=1000
    )
  output=response.choices[0].message.content
  st.write(output)
