from langchain_community.retrievers import WikipediaRetriever
from dotenv import load_dotenv

load_dotenv()


# Initialize the retriever (optional: set language and top_k)
retriever = WikipediaRetriever(top_k_results=2, lang="en")

# Define your query
query = "the geopolitical history of india and pakistan from the perspective of a chinese"

# Get relevant Wikipedia documents
docs = retriever.invoke(query)
for doc in docs:
    print(doc)