from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatOpenAI(model='gpt-4o-mini')

parser = JsonOutputParser()

prompt = PromptTemplate(
    input_variables=[],
    template="Give the name, age and city of a fictional person\n {format_instruction}",
    partial_variables={"format_instruction": parser.get_format_instructions()}
)



chain = prompt | model | parser
result = chain.invoke({'topic':'black hole'})
print(result)