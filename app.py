# Autora - Tais de Jesus Rodrigues.
# Projeto - consulta de CEP.

# requisição https - GET
import requests
import streamlit as st

# input de dados no CEP
st.title("Busca Cep")

cep = st.number_input("Digite seu CEP(somente números):")
# acesso a URL
if st.button("buscar"):
    url = f"https://viacep.com.br/ws/{cep:08.0f}/json/"
    resposta = requests.get(url)
    dados = resposta.json()
    # print

    st.success(f"Rua: {dados['logradouro']}")
    st.success(f"Bairro: {dados['bairro']}")
    st.success(f"Cidade: {dados['localidade']}")
    st.success(f"Uf: {dados['uf']}")
