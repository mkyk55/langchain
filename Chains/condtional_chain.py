from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal
load_dotenv()

model1 = ChatOpenAI(model="gpt-4o-mini")

parser = StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="Give the sentiment of a feedback")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

feedback = "The product quality is excellent and I am very satisfied with it."

prompt1 = PromptTemplate(
    template="Classify the sentiments of the follwing feedback text into positiove or negative text\n: {feedback} \n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions": parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model1 | parser2


prompt2 = PromptTemplate(
    template="write an appropriate response to this positive feedback text\n: {feedback}",
    input_variables=["feedback"]
)

prompt3 = PromptTemplate(
    template="write an appropriate response to this negative feedback text\n: {feedback}",
    input_variables=["feedback"]
)

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model1 | parser),
    (lambda x: x.sentiment == "negative", prompt3 | model1 | parser),
    lambda x: "No appropriate response available."
)

chain = classifier_chain | branch_chain

result = chain.invoke({"feedback": feedback})
print(result)