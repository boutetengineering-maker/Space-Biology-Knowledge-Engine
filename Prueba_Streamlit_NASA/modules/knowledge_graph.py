import streamlit as st

def show_graph():
    st.markdown("### Knowledge Graph of Publications")
    st.graphviz_chart('''
    digraph {
        "Microgravity" -> "Muscle Atrophy";
        "Rodents" -> "Microgravity";
        "Plants" -> "Spaceflight";
        "ISS" -> "Rodents";
        "ISS" -> "Plants";
        "Radiation" -> "DNA Damage";
    }
    ''')
