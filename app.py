import streamlit as st
from chatbot import answer_question
from utils.disclaimer import DISCLAIMER

st.set_page_config(page_title="AI Legal Research Assistant", layout="centered")

st.title("⚖️ AI Legal Research Assistant")

st.markdown(DISCLAIMER)

question = st.text_input("Ask a legal question (IPC / CrPC / CPC):")

if st.button("Get Answer"):
    if question.strip() != "":
        st.balloons()
        with st.spinner("Searching..."):
            answer, sources = answer_question(question)

        st.subheader("Answer:")
        st.write(answer)

        with st.expander("Law used"):
            for src in sources:
                st.write(src)

    else:
        st.warning("Please enter a valid question.")

st.markdown("---")

st.markdown("Made with ❤️ by Mandar More and happy to help the legal community. make sure to give reviews and star the repo on GitHub if you find it useful!")
st.markdown('more to come... stay tuned for updates!')