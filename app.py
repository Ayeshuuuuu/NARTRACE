import streamlit as st
from config.settings import APP_NAME
st.set_page_config(
    page_title=APP_NAME,
    page_icon="📖",
    layout="wide"
)
st.title("NARTRACE")
st.subheader(
    "Narrative Analysis and Structural Change Detection"
)
st.markdown(
    "Analyse how the underlying structure of a story "
    "changes between two versions."
)
st.divider()
st.header("Story Comparison")
col1, col2 = st.columns(2)
with col1:
    st.subheader("Original Story")
    original_story = st.text_area(
        "Enter original story",
        height=250,
        key="original"
    )
with col2:
    st.subheader("Modified Story")
    modified_story = st.text_area(
        "Enter modified story",
        height=250,
        key="modified"
    )
if st.button("Analyse Narrative Changes", type="primary"):
    if not original_story.strip() or not modified_story.strip():
        st.warning("Please enter both story versions.")
    else:
        st.info(
            "Story inputs received. "
            "The narrative analysis engine is under development."
        )
st.divider()
st.caption(
    "NARTRACE | Final Year Major Project | Development in Progress"
)