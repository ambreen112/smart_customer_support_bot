from agents import input_guardrail,RunContextWrapper,Agent,TResponseInputItem,GuardrailFunctionOutput,Runner
from configration.config import model
from context.offensive_lang import OffensiveLanguageOutput


guardrail_agent = Agent(
    name="Offensive Language Detector",
    instructions="Check if the user input contains offensive or disrespectful language. "
                 "Return a boolean field `is_offensive` set to true if found, false otherwise. "
                 "Also return the cleaned version of the input text as `clean_text`.",
    model=model,
    output_type=OffensiveLanguageOutput
)

@input_guardrail
async def offensive_language(
    ctx: RunContextWrapper[None],
    agent: Agent,
    input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    """
    Input guardrail that uses a separate agent to detect offensive language.
    """
    # Run guardrail agent with original input
    result = await Runner.run(guardrail_agent, input, context=ctx.context)

    # This assumes guardrail_agent returns: { "is_offensive": bool, "clean_text": str }
    final_data = result.final_output

    return GuardrailFunctionOutput(
        output_info=final_data.clean_text,
        tripwire_triggered= final_data.is_offensive
    )