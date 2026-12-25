
# from pathlib import Path
# from langchain_core.documents import Document

# raw_text = Path("FilesStorage/cricket.txt").read_text(encoding="utf-8")
# docs = [Document(page_content=raw_text, metadata={"source": "FilesStorage/cricket.txt"})]
# print(docs)

from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

chat_model = ChatOpenAI(model="gpt-4o-mini")

prompt = PromptTemplate(
    input_variables=["text"],
    template="write a summary of the following text:\n\n{text}"
)
print(">>>>>>>>>>>>>>>>>>>>>>>>SUMMARY>>>>>>>>>>>>>>>>>>>>")
parser = StrOutputParser()

loader = TextLoader("FilesStorage/cricket.txt", encoding="utf-8")
docs = loader.load()

chain  = prompt | chat_model | parser

result = chain.invoke({"text": docs[0].page_content})
print(result)