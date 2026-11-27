import pandas as pd
import plotly.express as px
import streamlit as st
from pathlib import Path

CIDADES = ["Belo Horizonte", "Betim", "Contagem"]
FONTE = "https://basedosdados.org/"


@st.cache_data
def carregar_dados():

    df = pd.read_csv(Path(__file__).parent / "numero_veiculos.csv")

    df = df[df["id_municipio_nome"].isin(CIDADES)]

    df = df[(df["ano"] == 2025) & (df["mes"] == 12)]

    df = df[["id_municipio_nome", "tipo_veiculo", "quantidade"]]
    df = df.groupby(["id_municipio_nome", "tipo_veiculo"], as_index=False)["quantidade"].sum()
    df = df[df["quantidade"] > 0]
    return df.sort_values(["id_municipio_nome", "quantidade"], ascending=[True, False]).reset_index(drop=True)


dados = carregar_dados()

st.title("Painel da frota de veículos - Belo Horizonte, Betim e Contagem")

st.sidebar.title("Menu")
visualizacao = st.sidebar.radio("Escolha a visualização:", ["Tabela", "Gráficos"])

if visualizacao == "Tabela":
    st.header("Tabela da frota por tipo de veículo (dezembro de 2025)")
    st.dataframe(dados, width="stretch")
else:
    st.header("Gráficos da frota por tipo de veículo (dezembro de 2025)")
    for cidade in CIDADES:
        df_cidade = dados[dados["id_municipio_nome"] == cidade]
        fig = px.pie(
            df_cidade,
            names="tipo_veiculo",
            values="quantidade",
            title=f"Frota de {cidade}",
        )
        st.plotly_chart(fig, width="stretch")

st.caption(f"Fonte dos dados: {FONTE}")
