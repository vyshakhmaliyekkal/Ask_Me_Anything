import streamlit as st
from langchain_community.llms import Ollama
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
import tempfile

st.set_page_config(page_title="Ask Me Anything - Chatbot", layout="wide")
st.title("💬 Ask Me Anything (Local Context Chatbot)")

# Initialize session states
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# File Upload
uploaded_file = st.file_uploader("Upload a PDF document", type="pdf")

if uploaded_file and st.session_state.vectorstore is None:

    with st.spinner("Processing document..."):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            tmp_path = tmp_file.name

        loader = PyPDFLoader(tmp_path)
        documents = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        docs = text_splitter.split_documents(documents)

        embeddings = OllamaEmbeddings(model="llama3")
        st.session_state.vectorstore = FAISS.from_documents(docs, embeddings)

    st.success("Document ready! You can start chatting below 👇")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if st.session_state.vectorstore:
    user_prompt = st.chat_input("Ask something from the document...")

    if user_prompt:
        # Show user message
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                relevant_docs = st.session_state.vectorstore.similarity_search(user_prompt)
                context = " ".join([doc.page_content for doc in relevant_docs])

                llm = Ollama(model="llama3")

                prompt = f"""
                You must answer ONLY from the provided context.
                If answer is not in the context, say:
                "Not found in provided content."

                Context:
                {context}

                Question:
                {user_prompt}
                """

                response = llm.invoke(prompt)
                st.markdown(response)

        # Save assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})