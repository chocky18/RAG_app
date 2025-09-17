from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
import config
from utils.pinecone_utils import get_or_create_index

# LLM
llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    temperature=0.2,
    openai_api_key=config.OPENAI_API_KEY
)

# Embeddings
embedding = OpenAIEmbeddings(
    model="text-embedding-3-small",
    openai_api_key=config.OPENAI_API_KEY
)

# Pinecone index (auto-create if missing)
index = get_or_create_index(config.PINECONE_INDEX, dimension=1536)

# Retriever
retriever = PineconeVectorStore(
    index=index,
    embedding=embedding,
    text_key="text"
).as_retriever(search_kwargs={"k": 3})
