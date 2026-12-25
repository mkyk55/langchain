from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI(model='gpt-4o-mini')

template_1 = PromptTemplate(
    input_variables=["topic"],
    template="write a detailed summary for the following topic: {topic}"
)

template_2 = PromptTemplate(
    input_variables=["text"],
    template="write a 5 line summary for the text: {text}"
)

parser = StrOutputParser()

chain = template_1 | model | parser | template_2 | model | parser
result = chain.invoke({'topic':'black hole'})
print(result)

# prompt1 = template_1.invoke({'topic':'black hole'})

# result = model.invoke(prompt1)

# prompt2 = template_2.invoke({'text':result.content})
# result1 = model.invoke(prompt2)
# print(result1.content)  