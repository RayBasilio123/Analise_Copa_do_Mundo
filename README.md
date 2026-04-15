# ⚽ Análise da Copa do Mundo FIFA — Dashboard Interativo

Dashboard interativo desenvolvido com **Streamlit** e **Plotly** para análise histórica das Copas do Mundo FIFA de 1930 a 2014.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-red?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.20+-purple?logo=plotly)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green?logo=pandas)

---

## Visualização

![Dashboard](assets/cerimonia-abertura-copa-do-mundo-qatar.jpg)

---

## Funcionalidades

### KPIs
| Indicador | Descrição |
|-----------|-----------|
| Edições | Total de Copas no período filtrado |
| Gols Marcados | Soma total de gols |
| Partidas | Total de jogos disputados |
| Público Total | Soma do público (em milhões) |
| Gols / Jogo | Média de gols por partida |
| Maior Campeão | País com mais títulos no período |

### Gráficos
- **Evolução Histórica** — Gols por edição e público ao longo dos anos
- **Desempenho dos Países** — Ranking de títulos e aparições em finais
- **Análise de Partidas** — Média de gols casa vs fora e por fase
- **Artilheiros & Equipes** — Top 15 goleadores históricos e países que mais marcaram
- **Recordes & Curiosidades** — Partidas com mais gols e expansão do torneio

### Filtros interativos
- Slider de período (1930 – 2014)
- Multiselect de países

---

## Estrutura do Projeto

```
├── app.py                          # Entry point
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── WorldCups.csv               # Dados por edição
│   ├── WorldCupMatches.csv         # Dados por partida
│   └── WorldCupPlayers.csv         # Dados por jogador
│
├── assets/
│   └── cerimonia-abertura-copa-do-mundo-qatar.jpg
│
└── src/
    ├── data/
    │   └── loader.py               # Carregamento e limpeza dos CSVs
    ├── styles/
    │   └── styles.py               # CSS e layout defaults
    └── components/
        ├── sidebar.py              # Filtros laterais
        ├── header.py               # Cabeçalho
        ├── kpis.py                 # Cards de KPI
        ├── tabela.py               # Tabela histórica
        └── charts/
            ├── historico.py        # Gols e público por edição
            ├── paises.py           # Títulos e finais
            ├── partidas.py         # Casa vs fora, fases
            ├── artilheiros.py      # Top scorers e equipes
            └── recordes.py         # Recordes e expansão
```

---

## Como Executar

**1. Clone o repositório**
```bash
git clone https://github.com/RayBasilio123/Analise_Copa_do_Mundo.git
cd Analise_Copa_do_Mundo
```

**2. Instale as dependências**
```bash
pip install -r requirements.txt
```

**3. Rode o dashboard**
```bash
streamlit run app.py
```

Acesse em: [http://localhost:8501](http://localhost:8501)

---

## Dados

Os datasets foram obtidos do [FIFA World Cup Dataset](https://www.kaggle.com/datasets/abecklas/fifa-world-cup) no Kaggle e cobrem todas as edições da Copa do Mundo FIFA de **1930 a 2014**.

| Arquivo | Registros | Descrição |
|---------|-----------|-----------|
| `WorldCups.csv` | 20 linhas | Uma linha por edição |
| `WorldCupMatches.csv` | 852 partidas | Resultados e estatísticas por jogo |
| `WorldCupPlayers.csv` | ~37.000 linhas | Jogadores e eventos por partida |

---

## Tecnologias

- [Streamlit](https://streamlit.io/) — Interface web interativa
- [Plotly](https://plotly.com/python/) — Gráficos interativos
- [Pandas](https://pandas.pydata.org/) — Manipulação de dados

---

*Dashboard desenvolvido por **Ray da Silva Basilio***
