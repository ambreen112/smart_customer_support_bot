from agents import Agent
from configration.config import model



human_agent = Agent(
    name="Human Agent",
    instructions="You are a helpful human support representative. Continue the conversation from the bot and assist with complex or sensitive issues.",
    model=model
)