import streamlit as st

from src.data.loader import load_data, apply_filters
from src.styles.styles import inject_css, section_title
from src.components.sidebar import render_sidebar
from src.components.header import render_header
from src.components.kpis import render_kpis
from src.components.tabela import render_tabela
from src.components.charts.historico import render_historico
from src.components.charts.paises import render_paises
from src.components.charts.partidas import render_partidas
from src.components.charts.artilheiros import render_artilheiros
from src.components.charts.recordes import render_recordes

# ── Configuração da página ────────────────────────────────────────────────────
st.set_page_config(
    page_title="Copa do Mundo FIFA - Dashboard",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ── Dados ─────────────────────────────────────────────────────────────────────
cups, matches, players = load_data()

# ── Sidebar / Filtros ─────────────────────────────────────────────────────────
ano_range, paises = render_sidebar(cups, matches)
cups_f, matches_f = apply_filters(cups, matches, ano_range, paises)

# ── Layout principal ──────────────────────────────────────────────────────────
render_header()
render_kpis(cups_f, matches_f)

section_title("Evolução Histórica")
render_historico(cups_f)

section_title("Desempenho dos Países")
render_paises(cups_f)

section_title("Análise de Partidas")
render_partidas(matches_f)

section_title("Artilheiros & Equipes")
render_artilheiros(matches_f, players)

section_title("Recordes & Curiosidades")
render_recordes(cups_f, matches_f)

section_title("Histórico de Edições")
render_tabela(cups_f)

st.caption("Dashboard criado com Streamlit + Plotly  •  Dados: FIFA World Cup Dataset")
