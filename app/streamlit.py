import streamlit as st
from retriever import retrieve_topics

st.set_page_config(layout="wide")

# ---------------- SIDEBAR ----------------

# ---- Developer Credit (TOP LEFT) ----
st.sidebar.markdown(
    """
    <div style="font-size:14px; color: gray; margin-bottom: 8px;">
        👨‍💻 Developed by <b>Habeeb Unissa</b>
    </div>
    <hr style="margin-top:5px; margin-bottom:10px;">
    """,
    unsafe_allow_html=True
)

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

    # ---- Bottom Credit (UNCHANGED) ----
    st.markdown(
        """
        <hr>
        <div style="text-align: center; color: gray; font-size: 14px;">
            Developed by <b>Habeeb Unissa</b>
        </div>
        """,
        unsafe_allow_html=True
    )
