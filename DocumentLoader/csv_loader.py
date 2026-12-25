from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='FilesStorage/Social_Network_Ads.csv')

docs = loader.lazy_load()

# print(len(docs))

for doc in docs:
    print(doc.page_content)
# print(docs[1].page_content)