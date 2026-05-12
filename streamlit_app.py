import streamlit as st


st.header('Les Boutons avec streamlit')

if st.button('Dites Bonjour !'):
    st.write("Bonjour tout le monde  bienvenue sur mon application streamlit !")
else:
    st.write('Aurevoir !')