import streamlit as st
import requests

BACKEND_URL="http://localhost:8000/ask"

st.set_page_config(page_title="AI Mental Health Therapist", layout="wide")
st.title("SAFESPACE-AI Mental Health Therapist")


#Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

user_input=st.chat_input("What's in your mind today?")    
if user_input:
    st.session_state.chat_history.append({"role":"user", "content":user_input})
    response=requests.post(BACKEND_URL, json={"message": user_input})

    st.session_state.chat_history.append({"role":"assistant", "content": f'{response.json()["response"]} WITH TOOL: [{response.json()["tool_called"]}]'})

    print(response.status_code)
    print(response.text)
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])    