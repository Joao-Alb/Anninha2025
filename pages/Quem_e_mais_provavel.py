import streamlit as st
import json
from games import ProbabilityGame

st.set_page_config(page_title="Quem é mais provável?", layout="centered")

if "game" not in st.session_state:
    st.session_state.game = None

def start_game(friend):
    st.session_state.game = ProbabilityGame(friend)

if st.session_state.game:
    st.session_state.game.run()

else:
    st.title("Quem é mais provável?")
    st.write("""
    Bem-vindo ao jogo "Quem é mais provável?"!
    Eu entrei em contato com seus amigos para perguntar quem eles acham que é mais provável de fazer certas coisas. Agora, é sua vez de adivinhar as respostas deles! Selecione o nome de um amigo e veja se você consegue acertar quem eles escolheram para cada pergunta.""")

    with open('data/probability_game_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    for friend in data.keys():
        st.button(data[friend]['name'], key=data[friend]['name'], on_click=start_game, args=(data[friend],))