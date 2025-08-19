from agents import output_guardrail,RunContextWrapper,Agent,TResponseOutputItem,GuardrailFunctionOutput,Runner
from configration.config import model
from context.offensive_lang import OffensiveLanguageOutput



guardrial_agent=Agent(
    name="output checker",
    instructions= "Detect if the given text contains offensive or harmful content. "
                 "Return `is_offensive` true/false and a `clean_text` version.",
    model="gpt-4o-mini",
    output_type=OffensiveLanguageOutput
)

@output_guardrail
async def offensive_output_guardrail(
    ctx:RunContextWrapper[None],
    agent:Agent,
    output: str | list[TResponseOutputItem]

) -> GuardrailFunctionOutput:
    """
    Output guardrail that uses a separate agent to check the bot's output.

    """
    Result = await Runner.run(guardrial_agent, output, context=ctx.context)

    return GuardrailFunctionOutput(
        output_info= Result.final_output.clean_text,
        tripwire_triggered= Result.final_output.is_offensive
    )