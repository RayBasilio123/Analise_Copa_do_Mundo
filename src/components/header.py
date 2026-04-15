import streamlit as st


def render_header() -> None:
    st.markdown("""
    <div class='main-header'>
        <h1 style='margin:0; font-size:2.2rem;'>&#9917; Copa do Mundo FIFA</h1>
        <p style='margin:4px 0 0 0; opacity:0.85;'>Dashboard Interativo &bull; 1930 &ndash; 2014</p>
    </div>
    """, unsafe_allow_html=True)
