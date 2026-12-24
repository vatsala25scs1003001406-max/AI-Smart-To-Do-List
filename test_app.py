import streamlit as st

st.title("Streamlit Test")

st.success("Streamlit is working properly!")

if st.button("Click Me"):
    st.write("Button is working!")