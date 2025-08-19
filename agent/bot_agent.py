from agents import Agent
from configration.config import model
from guardrail.input_guardrail import offensive_language
from tool.order_tool import get_order_status
from tool.faq_tool import get_faq_answer



bot_agent=Agent(
    name="Smart bot agent",
    instructions="You are a friendly customer support assistant. Help with FAQs, order tracking, and escalate when needed.",
    model=model,
    input_guardrails=[offensive_language],
    tools=[get_order_status, get_faq_answer]
   
 
)