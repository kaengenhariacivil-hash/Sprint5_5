import pandas as pd
import scipy.stats
import streamlit as st
import time

# 1. Estado da sessão (preservado entre reexecuções)
if 'experiment_no' not in st.session_state:
    st.session_state['experiment_no'] = 0

if 'df_experiment_results' not in st.session_state:
    st.session_state['df_experiment_results'] = pd.DataFrame(
        columns=['no', 'iterations', 'mean']
    )

# 2. Interface (Cabeçalho e espaço do gráfico)
st.header('Jogando uma moeda')
chart_placeholder = st.empty()


# 3. Função de simulação do lançamento
def toss_coin(n):
    trial_outcomes = scipy.stats.bernoulli.rvs(p=0.5, size=n)

    mean = None
    outcome_no = 0
    outcome_1_count = 0
    means_history = [0.5]  # Ponto inicial

    for r in trial_outcomes:
        outcome_no += 1
        if r == 1:
            outcome_1_count += 1
        mean = outcome_1_count / outcome_no
        means_history.append(mean)

        # Atualiza o gráfico no placeholder
        chart_placeholder.line_chart(means_history)
        time.sleep(0.05)

    return mean


# 4. Widgets de Entrada (Aparecem apenas UMA vez)
number_of_trials = st.slider('Número de tentativas?', 1, 1000, 10)
start_button = st.button('Executar')

# 5. Execução ao clicar no botão
if start_button:
    st.write(f'Executando o experimento de {number_of_trials} tentativas.')

    st.session_state['experiment_no'] += 1
    mean = toss_coin(number_of_trials)

    # Registra no histórico
    st.session_state['df_experiment_results'] = pd.concat(
        [
            st.session_state['df_experiment_results'],
            pd.DataFrame(
                data=[
                    [st.session_state['experiment_no'], number_of_trials, mean]
                ],
                columns=['no', 'iterations', 'mean'],
            ),
        ],
        axis=0,
    )

    st.session_state['df_experiment_results'] = (
        st.session_state['df_experiment_results'].reset_index(drop=True)
    )

# 6. Exibição da Tabela Final
st.write(st.session_state['df_experiment_results'])