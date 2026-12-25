from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
load_dotenv()

model1 = ChatOpenAI(model="gpt-4o-mini")
model2 = ChatOpenAI(model="gpt-4o-mini")

prompt1 = PromptTemplate(
    template="Generate simple and short note from the following text\n: {text}",
    input_variables=["text"]
)

prompt2 = PromptTemplate(
    template="Generate  5 short questions and answers from the following text\n: {text}",
    input_variables=["text"]
)

prompt3 = PromptTemplate(
    template="Merge the provided notes and quizzes into a single summary.\nNotes: {notes}\nQuizzes: {quizzes}",
    input_variables=["notes", "quizzes"]
)

parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
        "notes": prompt1 | model1 | parser,
        "quizzes": prompt2 | model2 | parser
    }
)

text = "Detailed information about cricket game and its rules "

merge_chain = prompt3 | model1 | parser
final_chain = parallel_chain | merge_chain

result = final_chain.invoke({"text": text})
print(result)



