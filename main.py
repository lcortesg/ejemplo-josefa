import os
import streamlit as st


def suma(n1, n2):
    return n1+n2

def main():

    st.write('# ¡Hola Jose! 👋')
    n1 = st.number_input(label="n1")
    n2 = st.number_input(label="n2")
    if n1 and n2:
        n3 = suma(n1,n2)
        st.write("Resultado")
        st.write(n3)

if __name__ == '__main__':
    main()
