from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda

#load the pdf
loader = PyPDFLoader('AI_ML_Overview_Test.pdf')
docs = loader.load()

#split the text into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""]
)
"""chunk_size	Maximum size of each text chunk
chunk_overlap	Number of characters repeated between chunks
separators	Defines where the text splitter should try to split text"""

chunks = splitter.split_documents(docs)

#generate embeddings in vector store
embedding_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store = FAISS.from_documents(chunks, embedding_model)


#retriever
retriever = vector_store.as_retriever(search_type = "similarity", search_kwargs={"k":2})

#augmentation
llm = ChatOllama(model="free01/gemma4:e4b")

prompt = PromptTemplate(
    template ="""
You are a helpful assistant. Answer only from the provided documents.
If the context is insufficient, just say you don't know.

{context}

Question: {question}
""",
input_variables=['context', 'question']
)

#building chain
def format_docs(retriev_docs):
    context = "\n\n".join(doc.page_content for doc in retriev_docs)
    return context

parallel_chain = RunnableParallel({
    'context':retriever | RunnableLambda(format_docs),
    'question': RunnablePassthrough()
})

parser = StrOutputParser()

main_chain = parallel_chain | prompt | llm | parser

response = main_chain.invoke("what is cinema? ")
print(response)