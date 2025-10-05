import streamlit as st
import pandas as pd
from modules.semantic_search import search_publications
from modules.ai_summary import summarize_results
from modules.knowledge_graph import show_graph
from modules.visualizations import show_overview

st.set_page_config(page_title="NASA Bioscience Dashboard", layout="wide")

st.sidebar.title("🧬 Navigation")
page = st.sidebar.radio("Go to:", ["Overview", "Semantic Search", "Knowledge Graph", "Analytics"])

if page == "Overview":
    st.title("🚀 NASA Bioscience Dashboard")
    show_overview()

elif page == "Semantic Search":
    st.title("🔍 Semantic Search")
    query = st.text_input("Enter your query:", "microgravity muscle atrophy")
    if query:
        results = search_publications(query)
        if results.empty:
            st.warning("No publications found for this query.")
        else:
            st.dataframe(results)
            summary = summarize_results(results)
            st.markdown("### Executive Summary")
            st.write(summary)

elif page == "Knowledge Graph":
    st.title("🧩 Knowledge Graph")
    show_graph()

elif page == "Analytics":
    st.title("📊 Analytics & Trends")
    st.markdown("Visual insights from 600+ NASA bioscience studies.")
