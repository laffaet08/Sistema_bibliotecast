import streamlit as st

# Título
st.title("Sistema de Biblioteca")

# Criar lista de livros
if "livros" not in st.session_state:
    st.session_state.livros = []

# =========================
# Cadastro de livros
# =========================
st.subheader("Cadastrar Livro")

nome_livro = st.text_input("Nome do Livro")
autor = st.text_input("Autor")

# Botão cadastrar
if st.button("Cadastrar Livro"):

    if nome_livro != "" and autor != "":

        livro = {
            "Nome": nome_livro,
            "Autor": autor,
            "Emprestado": False
        }

        st.session_state.livros.append(livro)

        st.success("Livro cadastrado com sucesso!")

    else:
        st.error("Preencha todos os campos.")

# =========================
# Listagem de livros
# =========================
st.subheader("Livros Cadastrados")

# Verificar se existem livros
if len(st.session_state.livros) == 0:

    st.warning("Nenhum livro cadastrado.")

else:

    # Percorrer lista de livros
    for i, livro in enumerate(st.session_state.livros):

        st.write(f"## {livro['Nome']}")
        st.write(f"Autor: {livro['Autor']}")

        # Status do livro
        if livro["Emprestado"] == False:
            st.success("Disponível")
        else:
            st.error("Emprestado")

        # Criar colunas
        col1, col2 = st.columns(2)

        # Botão emprestar
        with col1:

            if st.button("Emprestar", key=f"emp{i}"):

                st.session_state.livros[i]["Emprestado"] = True

                st.rerun()

        # Botão devolver
        with col2:

            if st.button("Devolver", key=f"dev{i}"):

                st.session_state.livros[i]["Emprestado"] = False

                st.rerun()

        st.divider()


                


        
                  