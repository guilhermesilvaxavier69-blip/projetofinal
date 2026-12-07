

import streamlit as st
import requests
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
        "texto": """
Como funciona o caminho até o título

• Copa África-Ásia-Pacífico: O campeão da Oceania enfrenta o campeão da África ou da Ásia em jogo único (a ordem alterna a cada ano e o mando é definido pelo ranking da FIFA). Quem vence encara o outro campeão restante (Ásia ou África) também em jogo único para definir o vencedor da chave.
• Dérbi das Américas: O campeão da Libertadores enfrenta o campeão da Concacaf em jogo único.
• Copa Challenger: O vencedor do Dérbi das Américas enfrenta o campeão da Copa África-Ásia-Pacífico em jogo único.
• Final da Copa Intercontinental: O vencedor da Copa Challenger enfrenta o campeão da Liga dos Campeões da UEFA (Champions League) em jogo único para decidir o título...
""",
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTSJoqdNOrxI7xQpM-__XEr-OLZXgY1Xs9phbmyP1XcTlOPKY7538pJFD0&s=10"
    },
    {
        "titulo": "Regras do intercontinental",
        "autor": "Guilherme Silva Xavier",
        "texto": "A Copa Intercontinental da FIFA é disputada anualmente em formato eliminatório de jogo único entre os campeões das seis confederações continentais (AFC, CAF, CONCACAF, CONMEBOL, OFC e UEFA), com o representante europeu entrando direto na final. Em caso de empate após 90 minutos em qualquer fase, há prorrogação de 30 minutos (dois tempos de 15) e, se persistir a igualdade, disputa por pênaltis.",
        "imagem": "https://thumb.wikimedia.org/wikipedia/pt/thumb/9/95/Copa_Intercontinental_da_FIFA.png/250px-Copa_Intercontinental_da_FIFA.png?utm_source=pt.wikipedia.org&utm_campaign=parser&utm_content=thumbnail"
    }
]

# ==========================================
# CABEÇALHO
# ==========================================

st.title("Intercontinental")
st.write("Regras e curiosidades sobre o intercontinental")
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
        "Aqui você encontrará conteúdos sobre o intercontinental."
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

elif pagina == "Sobre o intercotinental":

    st.header("Sobre um dos maiores campeonato de clubes do futebol.")

    # ALTERE as informações abaixo
    st.write(
        "Este projeto foi desenvolvido como atividade final "
        "do Curso de Programação Web para Meninas."
    )

    st.subheader("Objetivo")

    st.write(
        "Ajudar pessoas a descobrir curiosidades sobre o intercontinental"
        "Fãs de futebol."
    )

    st.subheader("Sobre a autora")

    st.write(
        "Meu nome é Guilherme Silva Xavier e este é o meu projeto."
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
               url = "https" + "://firestore." + "googleapis" + ".com/v1/projects/projeto-final-ff72b/databases/(default}/documents/hist%C3%B3rico%20de%20dados"
               dados = {
                  "fields": {
                     "nome": {"stringValue": nome},
                     "email": {"stringValue": email},
                     "mensagem": {"stringValue": mensagem}
                 }
              }
               r = requests.post(url, json=dados)
               st.write(r.status_code, r.text)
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
    f"© {datetime.now().year} | Desenvolvido por Guilherme Silva Xavier"
)

