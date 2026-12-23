from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, max_tokens=500)


# st.header("Research AI Tool Using OpenAI, Static Prompt and Streamlit")
# user_input = st.text_input("Enter your research query:")

# if st.button("summarize"):
#     processing = "Processing your request..."
#     print("User input:", user_input)
#     st.write(processing)

#     result = model.invoke(user_input)
#     print(result.content)
#     st.write(result.content)
#     processing = "Request processed."
#     st.write(processing)

st.header("Research AI Tool Using OpenAI, Dynamic Prompt and Streamlit")


paper_input = st.selectbox("Select a paper:", ["Attention all you need", "Paper 2", "Paper 3"])
style_input = st.selectbox("Select a style:", ["Code Oriented", "Technical", "Beginner Friendly"])
length_input = st.selectbox("Select a length:", ["Short(1-2 sentences)", "Medium (3-5 sentences)", "Long(6+ sentences)"])

template = PromptTemplate(
    input_variables=["paper_input", "style_input", "length_input"],
    template="Summarize the paper '{paper_input}' in '{style_input}' style and '{length_input}' length."
)

prompt = template.invoke({

    'paper_input': paper_input,
    'style_input': style_input,
    'length_input': length_input
})

if st.button("summarize"):
    processing = "Processing your request..."
    st.write(processing)

    result = model.invoke(prompt)
    st.write(result.content)
    processing = "Request processed."
    st.write(processing)
