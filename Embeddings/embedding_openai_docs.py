from langchain_openai import OpenAIEmbeddings

from dotenv import load_dotenv

load_dotenv()

documents=["Delhi is the capital of India", "Mumbai is the financial capital of India", "Bangalore is the tech hub of India"]

embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=32)
result  = embeddings.embed_documents(documents)
print(str(result))