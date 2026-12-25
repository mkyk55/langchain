from langchain_community.document_loaders import TextLoader, PyPDFLoader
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

loader = PyPDFLoader("FilesStorage/dl-curriculum.pdf")
docs = loader.load()
print(len(docs))
print(docs[0].page_content)
print(docs[1].metadata)

chain  = prompt | chat_model | parser

# result = chain.invoke({"text": docs[0].page_content})
# print(result)