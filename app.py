import streamlit as st

st.title("Simple Calculator Application")

a = st.number_input('Enter the number')
b = st.number_input('Enter the b value')
st.write('The sum is', a+b)