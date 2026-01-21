import streamlit as st
from retriever import retrieve_topics

st.set_page_config(layout="wide")

# ---------------- SIDEBAR ----------------
st.sidebar.title("🎓 Learning Journey")

level = st.sidebar.selectbox(
    "Choose your learning level",
    ["Beginner", "Intermediate", "Advanced"]
)

topic = st.sidebar.selectbox(
    "Choose topic",
    ["Python", "Machine Learning", "Data Science"]
)

generate = st.sidebar.button("🚀 Generate Learning Path")

# ---------------- MAIN PAGE ----------------
st.title("📘 Learning Path Generator")
st.write(
    "This tool generates a structured learning roadmap for "
    "Python, Machine Learning, and Data Science."
)

if generate:
    level_key = level.lower()
    topic_key = topic.lower().replace(" ", "_")

    topics = retrieve_topics(topic_key, level_key)

    if not topics:
        st.error("❌ No topics found for this selection.")
        st.stop()

    st.markdown(f"## 📅 {topic} — {level} Level")

    for idx, t in enumerate(topics, start=1):
        st.markdown(f"**{idx}. {t}**")

    st.success("🎉 Learning Path Generated Successfully!")
