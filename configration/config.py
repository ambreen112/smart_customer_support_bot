from decouple import config
from agents import AsyncOpenAI, OpenAIChatCompletionsModel


key = config("GEMINI_API_KEY")
base_url = config("base_url")


client = AsyncOpenAI(
    api_key= key,
    base_url= base_url
)


model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=client
)