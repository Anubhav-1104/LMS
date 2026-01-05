from langchain_ollama import ChatOllama , OllamaEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage , AIMessage
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_community.vectorstores import FAISS
import streamlit as st

llm = ChatOllama(model="gpt-oss:120b-cloud")
embed = OllamaEmbeddings(model='nomic-embed-text')

doc = PyPDFLoader(
    file_path='./COMPUTER NETWORKS NOTES.pdf'
).load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 200
)

text = text_splitter.split_documents(doc)
store = FAISS.from_documents(text , embed)
retriever = store.as_retriever(search_kwargs={"k": 3}) 

query = "What is OSI model"

# Create a prompt template
prompt_template = """You are a helpful assistant answering questions about computer networks.
Use the following context to answer the question. If you don't know the answer based on the context, say so.

Context: {context}

Question: {question}

Answer:"""

prompt = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)


# Format retrieved documents
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# Create RAG chain with LCEL
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# Use it
query = "What is OSI model and tell me its working?"
answer = rag_chain.invoke(query)
print(answer)
