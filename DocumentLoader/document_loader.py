from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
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

loader = DirectoryLoader(
    path="FilesStorage",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)
docs = loader.lazy_load()
for doc in docs:
    # print(doc.page_content)
    print(doc.metadata)
# print(len(docs))
# print(docs[0].page_content)
# print(docs[0].metadata)

chain  = prompt | chat_model | parser

# result = chain.invoke({"text": docs[0].page_content})
# print(result)