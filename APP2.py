from time import sleep
import streamlit as st

st.markdown(
    """
    <h1 style="text-align: center;">CDD</h1>
    <h4 style="text-align: center;">Calculador de Descontos</h4>
    """,
    unsafe_allow_html=True
)
st.divider()

produto = st.number_input('digite o preco do produto:', min_value=0.0, step=1.0,)
porcentagem = st.number_input('digite a  porcentagem de desconto:', min_value=0.0, max_value=100.0, step=1.0)

if st.button('calcular'):
 st.write('\nCalculando...')
 st.divider()
 sleep(2)
 total = produto * porcentagem / 100
 perda = produto - total

 st.success('O produto ficaria R${:.2f}'.format(perda))
 st.error('E perderia R${:.2f}'.format(total))

 st.divider()
