import streamlit as st
import pandas as pd


def _card(col: st.delta_generator.DeltaGenerator, value: str, label: str) -> None:
    col.markdown(f"""
    <div class='kpi-card'>
        <div class='kpi-value'>{value}</div>
        <div class='kpi-label'>{label}</div>
    </div>""", unsafe_allow_html=True)


def render_kpis(cups_f: pd.DataFrame, matches_f: pd.DataFrame) -> None:
    total_edicoes   = cups_f.shape[0]
    total_gols      = int(cups_f["GoalsScored"].sum())
    total_partidas  = int(cups_f["MatchesPlayed"].sum())
    total_pub       = cups_f["Attendance"].sum()
    media_gols_jogo = matches_f["TotalGoals"].mean()
    campeao_mais    = cups_f["Winner"].value_counts().idxmax() if not cups_f.empty else "-"
    qtd_titulos     = int(cups_f["Winner"].value_counts().max()) if not cups_f.empty else 0

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    _card(k1, str(total_edicoes),                        "Edições")
    _card(k2, f"{total_gols:,}",                         "Gols Marcados")
    _card(k3, f"{total_partidas:,}",                     "Partidas")
    _card(k4, f"{total_pub / 1_000_000:.1f}M",           "Público Total")
    _card(k5, f"{media_gols_jogo:.2f}",                  "Gols / Jogo")
    _card(k6, f"{campeao_mais} ({qtd_titulos}x)",        "Maior Campeão")

    st.markdown("<br>", unsafe_allow_html=True)
