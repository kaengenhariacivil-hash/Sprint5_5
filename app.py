import pandas as pd
import plotly.express as px
import streamlit as st

# Título e Cabeçalho do Aplicativo
st.header('Análise de Vendas de Veículos - Dashboard Interativo')
st.write('Selecione as opções abaixo para visualizar a análise exploratória dos dados de veículos.')

# Lendo os dados na raiz do projeto
car_data = pd.read_csv('vehicles_us.csv')  # Ajuste para 'vehicles.csv' se o seu arquivo estiver sem o '_us'

# --- OPÇÃO COM CAIXAS DE SELEÇÃO (CHECKBOX) ---
st.subheader('Visualização por Caixas de Seleção')

# Caixa de seleção para Histograma
build_histogram = st.checkbox('Criar um histograma da quilometragem (odometer)')

if build_histogram:
    st.write('Criando um histograma para a coluna odometer')
    fig_hist = px.histogram(car_data, x="odometer", title="Distribuição do Odômetro dos Veículos")
    st.plotly_chart(fig_hist, use_container_width='stretch')

# Caixa de seleção para Gráfico de Dispersão
build_scatter = st.checkbox('Criar um gráfico de dispersão (Preço vs Odômetro)')

if build_scatter:
    st.write('Criando um gráfico de dispersão comparando Preço e Odômetro')
    fig_scatter = px.scatter(car_data, x="odometer", y="price", title="Relação entre Preço e Odômetro")
    st.plotly_chart(fig_scatter, use_container_width='stretch')


# --- OPÇÃO ALTERNATIVA COM BOTÕES ---
st.write("---")
st.subheader('Visualização por Botões')

col1, col2 = st.columns(2)

with col1:
    hist_button = st.button('Gerar Histograma')
    if hist_button:
        st.write('Criando um histograma para o conjunto de dados...')
        fig = px.histogram(car_data, x="odometer", title="Histograma de Quilometragem")
        st.plotly_chart(fig, use_container_width='stretch')

with col2:
    scatter_button = st.button('Gerar Gráfico de Dispersão')
    if scatter_button:
        st.write('Criando um gráfico de dispersão para o conjunto de dados...')
        fig = px.scatter(car_data, x="odometer", y="price", title="Dispersão: Preço vs Quilometragem")
        st.plotly_chart(fig, use_container_width='stretch')
