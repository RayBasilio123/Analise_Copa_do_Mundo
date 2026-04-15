import streamlit as st
import pandas as pd


def render_sidebar(
    cups: pd.DataFrame,
    matches: pd.DataFrame,
) -> tuple[tuple[int, int], list[str]]:
    with st.sidebar:
        st.image("assets/cerimonia-abertura-copa-do-mundo-qatar.jpg", use_container_width=True)
        st.title("Filtros")

        anos = sorted(cups["Year"].unique())
        ano_range = st.select_slider(
            "Período",
            options=anos,
            value=(anos[0], anos[-1]),
        )

        paises_disponiveis = sorted(
            set(matches["Home Team Name"].dropna()) |
            set(matches["Away Team Name"].dropna())
        )
        selecionados = st.multiselect(
            "Selecionar países",
            paises_disponiveis,
            default=[],
            placeholder="Todos os países",
        )

        st.markdown("---")
        st.caption("Fonte: FIFA World Cup Dataset (Kaggle)")

    return ano_range, selecionados
