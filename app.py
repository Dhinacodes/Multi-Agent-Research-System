import streamlit as st
from main import run_crew
import os

st.set_page_config(page_title="Multi-Agent Research System", page_icon="🚀")

st.title("🚀 Multi-Agent Research System")
st.write("Your autonomous AI research team, powered by **Gemini**.")

st.header("Configuration")
model_options = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.5-pro", "gemini-1.5-flash"]
selected_model = st.selectbox("Select Gemini Model", model_options, index=0)

uploaded_file = st.file_uploader("Knowledge Base (Upload .txt)", type="txt")
if uploaded_file is not None:
    with open("knowledge_base.txt", "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success("Knowledge Base Updated!")

st.header("Research Topic")
topic = st.text_area("Enter your topic here:", height=100)
start_button = st.button("Start Research")

if start_button:
    if not topic:
        st.warning("Please enter a research topic.")
    else:
        st.info("The Crew is assembling... This may take a few minutes.")
        try:
            result = run_crew(topic, model_name=selected_model)
            st.success("Research Completed!")
            st.markdown("### Final Report")
            st.markdown(result)
        except Exception as e:
            st.error(f"An error occurred: {e}")
