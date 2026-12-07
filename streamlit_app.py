

import streamlit as st
from datetime import datetime

# ==========================================
# CONFIGURAÇÃO DO SITE
# ==========================================

# ALTERE o título da página
st.set_page_config(
    page_title="Intercontinental",
    page_icon="💻",
    layout="wide"
)

# ==========================================
# INFORMAÇÕES DO PROJETO
# ==========================================

# ALTERE o nome e a descrição do seu site
NOME_SITE = "Curiosidades sobre o intercontinental"
DESCRICAO = "Um espaço para descobrir sobre um dos maiores campeonatos de clubes do futebol."

# ALTERE os textos e imagens das publicações
POSTS = [
    {
        "titulo": "Chaveamento",
        "autor": "Guilherme Silva Xavier",
        "texto": "
Como funciona o caminho até o título

• Copa África-Ásia-Pacífico: O campeão da Oceania enfrenta o campeão da África ou da Ásia em jogo único (a ordem alterna a cada ano e o mando é definido pelo ranking da FIFA). Quem vence encara o outro campeão restante (Ásia ou África) também em jogo único para definir o vencedor da chave.
• Dérbi das Américas: O campeão da Libertadores enfrenta o campeão da Concacaf em jogo único.
• Copa Challenger: O vencedor do Dérbi das Américas enfrenta o campeão da Copa África-Ásia-Pacífico em jogo único.
• Final da Copa Intercontinental: O vencedor da Copa Challenger enfrenta o campeão da Liga dos Campeões da UEFA (Champions League) em jogo único para decidir o título..",
        "imagem": "https://picsum.photos/seed/projeto1/800/350"
    },
    {
        "titulo": "Minha segunda publicação",
        "autor": "Seu nome",
        "texto": "Escreva aqui o conteúdo da segunda publicação.",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTDYuPgOiSdkYKXeXpntATr_MQZtsoKbcuQTD1VDT4Iig&s"
    }
]

# ==========================================
# CABEÇALHO
# ==========================================

st.title(NOME_SITE)
st.write(DESCRICAO)
st.divider()

# ==========================================
# MENU DE NAVEGAÇÃO
# ==========================================

with st.sidebar:
    st.header("Menu")

    pagina = st.radio(
        "Escolha uma página:",
        ["Início", "Sobre", "Contato"]
    )

    st.divider()
    st.write("Projeto Final 2026")
    st.write("GRACE ICMC USP")

# ==========================================
# PÁGINA INICIAL
# ==========================================

if pagina == "Início":

    st.header("Bem-vindo ao meu site!")

    # ALTERE o texto de apresentação
    st.write(
        "Este é o meu projeto final do Curso de Programação Web. "
        "Aqui você encontrará conteúdos sobre o tema escolhido."
    )

    st.subheader("Publicações")

    # Campo de pesquisa
    pesquisa = st.text_input("Pesquisar publicações:")

    for post in POSTS:

        # Verifica se a publicação corresponde à pesquisa
        if pesquisa.lower() in post["titulo"].lower():

            with st.container(border=True):

                st.image(post["imagem"], use_container_width=True)

                st.subheader(post["titulo"])

                st.caption("Publicado por: " + post["autor"])

                st.write(post["texto"])

# ==========================================
# PÁGINA SOBRE
# ==========================================

elif pagina == "Sobre":

    st.header("Sobre o projeto")

    # ALTERE as informações abaixo
    st.write(
        "Este projeto foi desenvolvido como atividade final "
        "do Curso de Programação Web para Meninas."
    )

    st.subheader("Objetivo")

    st.write(
        "Apresente aqui o objetivo do seu projeto "
        "e explique para quem ele foi desenvolvido."
    )

    st.subheader("Sobre a autora")

    st.write(
        "Meu nome é SEU NOME e este é o meu projeto."
    )

# ==========================================
# PÁGINA CONTATO
# ==========================================

elif pagina == "Contato":

    st.header("Entre em contato")

    st.write("Preencha os campos abaixo.")

    with st.form("formulario_contato"):

        nome = st.text_input("Nome")

        email = st.text_input("E-mail")

        mensagem = st.text_area("Mensagem")

        enviar = st.form_submit_button("Enviar mensagem")

        if enviar:

            if nome and email and mensagem:

                # Neste primeiro modelo, os dados não
                # são armazenados em banco de dados.
                st.success(
                    "Formulário preenchido com sucesso! "
                    "Esta é uma demonstração."
                )

            else:
                st.warning("Preencha todos os campos.")

# ==========================================
# RODAPÉ
# ==========================================

st.divider()

# ALTERE o nome da autora
st.caption(
    f"© {datetime.now().year} | Desenvolvido por SEU NOME"
)

