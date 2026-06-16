import streamlit as st

st.set_page_config(page_title="YouTube Comment Analyzer", page_icon="📊")
st.title("YouTube Comment Intelligence System 🚀")
st.write("Welcome to the AI-powered YouTube comment analyzer! *(Backend currently in development)*")

url = st.text_input("Enter YouTube Video URL:")
if st.button("Analyze Comments"):
    st.info("System integration (OpenAI API, FAISS, RAG pipeline) is currently underway. Check back soon!")