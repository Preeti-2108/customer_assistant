from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

TRAVEL_DOCS = [
    Document(page_content="Atlantis The Palm, 5-star, AED 1200/night, beachfront, waterpark, family-friendly"),
    Document(page_content="Rove Downtown, 3-star, AED 350/night, city center, metro access, budget-friendly"),
    Document(page_content="Address Boulevard, 5-star, AED 900/night, Burj Khalifa views, rooftop pool, luxury"),
    Document(page_content="Premier Inn Dubai, 2-star, AED 200/night, budget, near airport"),
    Document(page_content="Museum of Illusions Dubai, AED 95/person, indoor, family, interactive, 2 hours"),
    Document(page_content="Desert Safari Dubai, AED 250/person, adventure, sunset, BBQ dinner, dune bashing"),
    Document(page_content="Dubai Frame, AED 50/person, landmark, panoramic views, sightseeing, 1 hour"),
    Document(page_content="Dhow Cruise Marina, AED 120/person, romantic, dinner cruise, evening, 2 hours"),
    Document(page_content="Global Village, AED 25/person, cultural, outdoor, food, family, seasonal"),
    Document(page_content="IMG Worlds of Adventure, AED 345/person, theme park, family, full day"),
]

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(documents=TRAVEL_DOCS, embedding=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

def retrieve(query: str) -> str:
    docs = retriever.invoke(query)
    return "\n".join(f"- {doc.page_content}" for doc in docs)
