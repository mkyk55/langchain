from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
from openai import embeddings
from sklearn.metrics.pairwise import cosine_similarity

embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=300)
documents=["Delhi is the capital of India", "Mumbai is the financial capital of India", "Bangalore is the tech hub of India", 
           "Chennai is known for its cultural heritage", "Kolkata is famous for its art and literature", "Delhi is very populous"]

query = "Which city is capital"
query_embedding = embeddings.embed_query(query)
document_embeddings = embeddings.embed_documents(documents)

scores = cosine_similarity([query_embedding], document_embeddings)[0]
print(scores)
index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]

print(query)
print(documents[index])
print(f"Similarity score: {score}")