from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import requests
from langchain_core.tools import InjectedToolArg
from typing import Annotated

load_dotenv()

@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
    """this function fetches the currency conversion factor between base_currency and target_currency"""
    response = requests.get(
        f"https://v6.exchangerate-api.com/v6/11234ecff91ba5948653df62/latest/{base_currency}/",
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    conversion_factor = data["conversion_rates"].get(target_currency)
    if conversion_factor is None:
        raise ValueError(
            f"Conversion factor not found for {target_currency} in {base_currency} response."
        )
    return float(conversion_factor)

@tool
def convert(base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
    """given a currency conversion rate this function calculates the target currency value from a given base currency value"""
    return base_currency_value * conversion_rate

conversion_factor  = get_conversion_factor.invoke({"base_currency": "USD", "target_currency": "INR"})

convert.invoke({"base_currency_value": 10, "conversion_rate":  conversion_factor})
# tool_binding
llm = ChatOpenAI(model="gpt-4o-mini")
llm_with_tools = llm.bind_tools([get_conversion_factor, convert])

messages = [HumanMessage(content="what is the conversion factor between USD and INR and based on that you can convert it into INR for 10 USD")]
# print(messages)
ai_message = llm_with_tools.invoke(messages)
# print(ai_message.tool_calls)

for tool_call in ai_message.tool_calls:
    if tool_call['name'] == "get_conversion_factor":
        conversion_rate = float(get_conversion_factor.invoke(tool_call["args"]))
        messages.append({"tool": "get_conversion_factor", "result": conversion_rate})
    elif tool_call['name'] == "convert":
        tool_call["args"]["conversion_rate"] = conversion_rate
        converted_value = float(convert.invoke(tool_call["args"]))
        messages.append({"tool": "convert", "result": converted_value})

print(llm_with_tools.invoke(messages).content)