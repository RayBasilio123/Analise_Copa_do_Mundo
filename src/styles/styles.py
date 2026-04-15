import streamlit as st


CSS = """
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(135deg, #1a472a 0%, #2d6a4f 50%, #1a472a 100%);
        border-radius: 12px;
        margin-bottom: 1.5rem;
        color: white;
    }
    .kpi-card {
        background: linear-gradient(135deg, #1a472a, #2d6a4f);
        border-radius: 10px;
        padding: 1rem 1.2rem;
        color: white;
        text-align: center;
    }
    .kpi-value { font-size: 2rem; font-weight: 700; }
    .kpi-label { font-size: 0.85rem; opacity: 0.85; margin-top: 4px; }
    .section-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #1a472a;
        border-left: 4px solid #2d6a4f;
        padding-left: 10px;
        margin: 1.5rem 0 0.8rem 0;
    }
</style>
"""

LAYOUT_DEFAULTS = dict(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font_color="#333",
)


def inject_css() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def section_title(text: str) -> None:
    st.markdown(f"<div class='section-title'>{text}</div>", unsafe_allow_html=True)
