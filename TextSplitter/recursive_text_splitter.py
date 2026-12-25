from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter, CharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
    
loader = PyPDFLoader(file_path='FilesStorage/Mayank_kumar.pdf')
docs = loader.load()

recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=0,
)

# chunks = text_splitter.split_text(docs[0].page_content)

chunks = recursive_splitter.split_documents(docs)
# print(chunks[0])
# print("----------------------------------")
# print(chunks[1])

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}:")
    print(chunk)
    print()