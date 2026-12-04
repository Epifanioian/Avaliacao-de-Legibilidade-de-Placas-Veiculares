import os
import cv2
import numpy as np
import pandas as pd
import streamlit as st
import joblib

st.set_page_config(
    page_title="Avaliação de Placas Veiculares",
    layout="wide"
)

pasta_projeto = os.path.dirname(os.path.abspath(__file__))

modelo = joblib.load(
    os.path.join(pasta_projeto, "modelo", "modelo_svm.pkl")
)

caracteristicas = joblib.load(
    os.path.join(pasta_projeto, "modelo", "caracteristicas.pkl")
)

def entropia_manual(imagem):
    hist = np.bincount(imagem.ravel(), minlength=256)
    prob = hist / hist.sum()
    prob = prob[prob > 0]
    return -np.sum(prob * np.log2(prob))

def descritores(imagem):
    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

    media = np.mean(cinza)
    variancia = np.var(cinza)
    desvio = np.std(cinza)
    minimo = np.min(cinza)
    maximo = np.max(cinza)
    amplitude = maximo - minimo
    entropia = entropia_manual(cinza)

    diferenca_h = np.mean(
        np.abs(cinza[:, 1:].astype(float) - cinza[:, :-1].astype(float))
    )

    diferenca_v = np.mean(
        np.abs(cinza[1:, :].astype(float) - cinza[:-1, :].astype(float))
    )

    return [
        media,
        variancia,
        desvio,
        minimo,
        maximo,
        amplitude,
        entropia,
        diferenca_h,
        diferenca_v
    ]

st.title("Avaliação de Legibilidade de Placas Veiculares")
st.sidebar.header("Informações do projeto")
st.sidebar.write("Aluno: Ian Epifânio Soares de Sousa")
st.sidebar.write("Professor: Matheus Santos Araújo")
st.sidebar.write("Tema: Carros e Motos")
st.sidebar.write("Modelo: SVM — RBF")

st.sidebar.divider()

st.sidebar.metric("Dataset de desenvolvimento", "150 imagens")
st.sidebar.metric("Teste externo", "30 imagens")
st.sidebar.metric("Acurácia externa do SVM", "63,33%")

aba1, aba2 = st.tabs([
    "Classificação de placas",
    "Desempenho dos modelos"
])

with aba1:

    st.subheader("Analisar uma placa")

    st.write(
        "Envie uma imagem contendo uma placa veicular já recortada "
        "para avaliar sua legibilidade."
    )

    arquivo = st.file_uploader(
        "Selecione uma imagem",
        type=["jpg", "jpeg", "png", "webp"]
    )

    if arquivo is not None:

        bytes_imagem = np.frombuffer(
            arquivo.getvalue(),
            dtype=np.uint8
        )

        imagem = cv2.imdecode(
            bytes_imagem,
            cv2.IMREAD_COLOR
        )

        if imagem is None or min(imagem.shape[:2]) < 2:
            st.error("Não foi possível analisar essa imagem.")
            st.stop()

        imagem_rgb = cv2.cvtColor(
            imagem,
            cv2.COLOR_BGR2RGB
        )

        valores = descritores(imagem)

        entrada = pd.DataFrame(
            [valores],
            columns=caracteristicas
        )

        resultado = modelo.predict(entrada)[0]

        coluna1, coluna2 = st.columns(2)

        with coluna1:
            st.subheader("Imagem enviada")
            st.image(imagem_rgb)

        with coluna2:
            st.subheader("Resultado da análise")

            if resultado == "legivel":
                st.success("PLACA LEGÍVEL")

            elif resultado == "parcialmente_legivel":
                st.warning("PLACA PARCIALMENTE LEGÍVEL")

            else:
                st.error("PLACA ILEGÍVEL")

            st.write("Classificação realizada pelo modelo SVM.")

        st.divider()

        st.subheader("Descritores extraídos")

        tabela = pd.DataFrame({
            "Descritor": caracteristicas,
            "Valor": valores
        })

        st.dataframe(
            tabela.round(4),
            width="stretch", 
            hide_index=True
        )

    st.info(
        "A classificação pode apresentar erros."
    )

with aba2:

    st.subheader("Comparação entre KNN e SVM")

    coluna1, coluna2, coluna3 = st.columns(3)

    coluna1.metric("KNN - Teste externo", "50%")
    coluna2.metric("SVM - Teste externo", "63,33%")
    coluna3.metric("Melhor modelo", "SVM")

    resultados = pd.DataFrame({
        "Modelo": ["KNN", "SVM"],
        "Teste interno (%)": [57.78, 62.22],
        "Teste externo (%)": [50.00, 63.33]
    })

    st.bar_chart(
        resultados.set_index("Modelo")
    )

    st.dataframe(
        resultados,
        use_container_width=True,
        hide_index=True
    )

    st.write(
        "O SVM apresentou melhor desempenho na avaliação externa, "
        "acertando 19 das 30 imagens analisadas."
    )

    st.warning(
        "A classe parcialmente legível apresentou maior dificuldade "
        "de classificação."
    )