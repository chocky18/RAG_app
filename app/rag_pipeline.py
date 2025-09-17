from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from dependencies import llm, retriever

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True,
    output_key="answer"
)

conversation_chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever=retriever,
    memory=memory,
    chain_type="stuff",
    return_source_documents=True
)
