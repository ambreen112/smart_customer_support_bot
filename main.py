from agents import Runner,set_tracing_disabled,InputGuardrailTripwireTriggered
from agent.bot_agent import bot_agent
import logging
import asyncio

set_tracing_disabled(True)
logging.basicConfig(level=logging.INFO)

async def main():
    try:
        user_input = input("Enter your prompt: ")
        
        res = await Runner.run(
            starting_agent=bot_agent,
            input=user_input
        )

        print(res.final_output)

    except InputGuardrailTripwireTriggered as ex:
        print("Error : invalid prompt")

asyncio.run(main())



