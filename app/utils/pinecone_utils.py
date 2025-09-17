from pinecone import Pinecone, ServerlessSpec
import config

def get_or_create_index(name: str, dimension: int = 1536):
    pc = Pinecone(api_key=config.PINECONE_API_KEY)

    existing = [i["name"] for i in pc.list_indexes()]
    if name not in existing:
        pc.create_index(
            name=name,
            dimension=dimension,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1")
        )
    return pc.Index(name)
