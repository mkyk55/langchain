from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")
result = llm.invoke("tell me about Italy, convert this to danish language", temperature=0.7, max_tokens=100)
print(result.content)