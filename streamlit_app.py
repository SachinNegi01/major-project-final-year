import streamlit as st

st.set_page_config(page_title="AI Assistant", layout="centered")

st.title("AI Visual Assistant")
st.write("Select a feature to run:")

col1, col2 = st.columns(2)

with col1:
    if st.button("📷 Object Detection"):
        st.switch_page("pages/1_Object_Detection.py")

with col2:
    if st.button("🎤 Voice Assistant"):
        st.switch_page("pages/2_Voice_Assistant.py")