import streamlit as st

def show_graph():
    st.markdown("### Knowledge Graph Placeholder")
    st.graphviz_chart('''
    digraph {
        "Microgravity" -> "Muscle Atrophy";
        "Rodents" -> "Microgravity";
        "ISS Experiments" -> "Rodents";
    }
    ''')
