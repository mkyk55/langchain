from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
    
loader = PyPDFLoader(file_path='FilesStorage/Mayank_kumar.pdf')
docs = loader.load()

text_splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=""
)

# chunks = text_splitter.split_text(docs[0].page_content)

chunks = text_splitter.split_documents(docs)
# print(chunks[0])
# print("----------------------------------")
# print(chunks[1])

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
    print()