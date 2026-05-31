import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="A Evolução dos Gigantes dos Céus",
    page_icon="✈️",
    layout="wide"
)

df = pd.read_csv("avioes.csv")
df = df.sort_values("Ano")

media_passageiros = df["Passageiros"].mean()
media_alcance = df["Alcance"].mean()

st.title("✈️ A Evolução dos Gigantes dos Céus")

st.markdown("""
Explore a evolução da aviação comercial através das décadas,
comparando capacidade, alcance e características técnicas das aeronaves.
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("✈️ Aeronaves", len(df))

with col2:
    st.metric("🏭 Fabricantes", df["Fabricante"].nunique())

with col3:
    st.metric(
        "👥 Capacidade Média",
        f"{int(df['Passageiros'].mean())} passageiros"
    )

st.markdown("---")

categoria = st.selectbox(
    "Filtrar por categoria",
    ["Todas"] + sorted(df["Tipo"].unique().tolist())
)

if categoria != "Todas":
    df_filtrado = df[df["Tipo"] == categoria]
else:
    df_filtrado = df.copy()

aviao_escolhido = st.selectbox(
    "Escolha uma aeronave",
    df_filtrado["Modelo"].unique()
)

dados_do_aviao = df[df["Modelo"] == aviao_escolhido].iloc[0]

st.markdown("---")
st.header(f"🔎 Raio-X Técnico — {aviao_escolhido}")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🏭 Fabricante",
        dados_do_aviao["Fabricante"]
    )

with col2:
    diff_pass = dados_do_aviao["Passageiros"] - media_passageiros

    st.metric(
        "👥 Capacidade",
        f"{dados_do_aviao['Passageiros']} passageiros",
        delta=f"{diff_pass:.0f} vs média"
    )

with col3:
    diff_alcance = dados_do_aviao["Alcance"] - media_alcance

    st.metric(
        "🌍 Alcance",
        f"{dados_do_aviao['Alcance']} km",
        delta=f"{diff_alcance:.0f} km vs média"
    )

with col4:
    st.metric(
        "✈️ Categoria",
        dados_do_aviao["Tipo"]
    )

st.markdown("---")
st.subheader("📈 Evolução da Aviação ao Longo do Tempo")

df_grafico = df_filtrado.copy()

df_grafico["Destaque"] = df_grafico["Modelo"].apply(
    lambda x: "Selecionado" if x == aviao_escolhido else "Outros"
)

grafico_tempo = px.scatter(
    df_grafico,
    x="Ano",
    y="Passageiros",
    size="Alcance",
    color="Destaque",
    text="Modelo",
    hover_name="Modelo",
    color_discrete_map={
        "Selecionado": "#FF4B4B",
        "Outros": "lightgrey"
    }
)

grafico_tempo.update_traces(
    textposition="top center"
)

st.plotly_chart(
    grafico_tempo,
    use_container_width=True
)

st.markdown("---")
st.subheader("📊 Comparativo de Alcance")

grafico_barras = px.bar(
    df_filtrado,
    x="Modelo",
    y="Alcance",
    color="Fabricante",
    text_auto=True
)

st.plotly_chart(
    grafico_barras,
    use_container_width=True
)

st.markdown("---")
st.subheader("🏆 Top 5 Maiores Alcances")

top5 = (
    df.sort_values("Alcance", ascending=False)
      .head(5)
      [["Modelo", "Alcance"]]
      .reset_index(drop=True)
)

for i, row in top5.iterrows():
    medalha = ["🥇", "🥈", "🥉", "🏅", "🏅"][i]

    st.write(
        f"{medalha} **{row['Modelo']}** — {row['Alcance']} km"
    )

st.markdown("---")
st.subheader("⭐ Destaques")

maior_alcance = df.loc[df["Alcance"].idxmax()]
maior_capacidade = df.loc[df["Passageiros"].idxmax()]

st.success(
    f"Maior alcance: {maior_alcance['Modelo']} ({maior_alcance['Alcance']} km)"
)

st.info(
    f"Maior capacidade: {maior_capacidade['Modelo']} ({maior_capacidade['Passageiros']} passageiros)"
)

st.markdown("---")
st.subheader("📉 Evolução da Capacidade de Passageiros")

grafico_linha = px.line(
    df.sort_values("Ano"),
    x="Ano",
    y="Passageiros",
    color="Fabricante",
    markers=True
)

st.plotly_chart(
    grafico_linha,
    use_container_width=True
)

st.markdown("---")
st.caption(
    "Projeto desenvolvido com Python, Pandas, Streamlit e Plotly."
)
st.markdown("---")
st.caption(
    "Desenvolvido por Fabian Miguel"
)