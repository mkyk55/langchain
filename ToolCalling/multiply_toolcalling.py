from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import requests

load_dotenv()

@tool
def multiply(a: int, b: int) -> int:
    """Given 2 numbers a and b this tool returns their product"""
    return a * b

# print(multiply.invoke({'a':3, 'b':4}))


llm = ChatOpenAI(model="gpt-4o-mini", timeout=10, max_retries=1)
ll_with_tools = llm.bind_tools([multiply])
ll_with_tools.invoke("Hi how are you?")
query = HumanMessage(content="can you multiply 2 by 8")
messages = [query]
result = ll_with_tools.invoke(messages)
# print(result)
tool_result = multiply.invoke({'a': 2, 'b': 8})
# print(tool_result)
messages.append(HumanMessage(content=str(tool_result)))
# print(messages)
# ll_with_tools.invoke(messages)
print(ll_with_tools.invoke(messages).content)
