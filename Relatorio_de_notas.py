import streamlit as st
import matplotlib
matplotlib.use("Agg")  
import matplotlib.pyplot as plt
import os
arquivo = "notas.txt"
 
st.title("📚 Sistema de Relatórios de Notas")

st.header("Cadastro de notas")
nome= st.text_input('Digite seu nome:')

serie=st.selectbox('Escolha sua série:', ['1ºD', '2ºD','3ºD'])

nota1 = st.number_input('Digite a Nota 1:', min_value=0.0, max_value=10.0, step=0.1)
nota2 = st.number_input('Digite a Nota 2:', min_value=0.0, max_value=10.0, step=0.1)
nota3 = st.number_input('Digite a Nota 3:', min_value=0.0, max_value=10.0, step=0.1)


if st.button("Enviar"):
    if nome.strip() == "":
        st.error("O nome não pode estar em branco.")
    else:
        with open(arquivo, "a", encoding="utf-8") as f:
            f.write(f"{nome},{serie},{nota1},{nota2},{nota3}\n")
        st.success("Dados cadastrados com sucesso!")

st.header("📊 Relatórios")

if os.path.exists(arquivo):
    with open(arquivo, "r", encoding="utf-8") as f:
        linhas = f.readlines()

    alunos = []
    for linha in linhas:
        partes = linha.strip().split(",")
        if len(partes) == 5:
            nome, serie, n1, n2, n3 = partes
            n1, n2, n3 = float(n1), float(n2), float(n3)
            media = (n1 + n2 + n3) / 3
            alunos.append((nome, serie, media))
    if alunos:
        medias_serie = {}
        for nome, serie, media in alunos:
            if serie not in medias_serie:
                medias_serie[serie] = []
            medias_serie[serie].append(media)

        st.subheader("Média geral por série")
        for serie, lista in medias_serie.items():
            media_geral = sum(lista) / len(lista)
            st.write(f"**{serie}** → Média geral: **{media_geral:.2f}**")   
            
    else:
        st.info("Nenhum aluno cadastrado ainda.")

    serie_selecionada = st.selectbox("Escolha uma série para ver o gráfico:", list(medias_serie.keys()))
    nomes = [n for n, s, m in alunos if s == serie_selecionada]
    medias = [m for n, s, m in alunos if s == serie_selecionada]

    if nomes:
        fig, ax= plt.subplots()
        ax.bar(nomes, medias, color="blue")
        ax.set_title(f"Médias Finais - {serie_selecionada}")
        ax.set_xlabel("Alunos")
        ax.set_ylabel("Média")
        plt.xticks(rotation=45)
        st.pyplot(fig)


