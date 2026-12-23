from langchain_core.prompts import MessagesPlaceholder, ChatPromptTemplate

# chat template
chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful customer support assistant.'),
    MessagesPlaceholder(variable_name="chat_history"),
    ('human', '{query}'),
])

# load chat history
chat_history = []
with open("chat_history.txt") as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt with message placeholder
chat_prompt = chat_template.invoke({"chat_history": chat_history, "query": "when i get my refund"})
print(chat_prompt)