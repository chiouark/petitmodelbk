import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI



st.set_page_config(page_title="Demo LangChain + Streamlit")

st.title("💬 Chat LangChain")

user_input = st.text_input("Pose ta question:")

if user_input:
    # Modèle OpenAI
    chat = ChatOpenAI(
        model_name="gpt-4o-mini",
        temperature=0
    )

    # Prompt simple
    prompt = PromptTemplate(
        input_variables=["question"],
        template="Réponds de manière concise à cette question : {question}"
    )

    chain = chat|prompt
    response = chain.invoke(user_input)

    st.write("**Réponse :**", response)
