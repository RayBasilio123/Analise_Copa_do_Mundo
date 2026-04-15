import streamlit as st
import pandas as pd


def render_tabela(cups_f: pd.DataFrame) -> None:
    tabela = cups_f[[
        "Year", "Country", "Winner", "Runners-Up",
        "Third", "GoalsScored", "MatchesPlayed", "Attendance",
    ]].copy()
    tabela.columns = ["Ano", "País-Sede", "Campeão", "Vice", "3º Lugar", "Gols", "Partidas", "Público"]
    tabela["Público"] = tabela["Público"].apply(
        lambda v: f"{int(v):,}" if pd.notna(v) else "-"
    )

    st.dataframe(
        tabela.sort_values("Ano", ascending=False).reset_index(drop=True),
        use_container_width=True,
        hide_index=True,
    )
