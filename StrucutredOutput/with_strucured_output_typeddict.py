from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
from typing import TypedDict, Annotated
load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

# Schema
class Review(TypedDict):
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[str, "The overall sentiment of the review"]
    conclusion: Annotated[str, "The final conclusion drawn from the review"]
    key_themes: Annotated[list[str], "The key themes or aspects highlighted in the review"]

structured_model = model.with_structured_output(Review)


result = structured_model.invoke("""Write a detailed, well-rounded review and overall description of a Samsung Galaxy smartphone in flowing paragraph form. Begin by exploring its standout hardware and core features, highlighting the vibrant AMOLED display, smooth refresh rate, reliable processor performance for gaming and multitasking, and versatile camera setup across daylight and low-light Nightography. Transition into an honest critique of Samsung’s One UI software experience, discussing its deep customization options, fluid animations, practical Galaxy AI features, pre-installed apps, and long-term update commitment. Next, break down the real-world battery backup, covering typical screen-on time, standby efficiency, heavy-usage endurance, and wired or wireless charging speeds. 
                                    Conclude with a balanced overall description and verdict that weighs the phone's biggest strengths 
                                    against any minor drawbacks, clearly explaining who will get the best value out of the device. Keep the tone 
                                    informative, natural, and engaging throughout.""")
print(result)