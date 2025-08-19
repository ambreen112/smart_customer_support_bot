from agents import function_tool


@function_tool
def get_faq_answer(question: str):
     """
    Returns an FAQ answer about orders, delivery, payments, and support contact.
    """
     faqs = {
        "return policy": "You can return any order within 15 days after purchasing.",
        "delivery time": "Orders are usually delivered within 4 to 5 business days.",
        "payment methods": "We accept credit cards, debit cards, PayPal, and Apple Pay.",
        "contact support": "You can reach our support team at support@example.com or call 123-456-7890."
    }
     q_lower = question.lower()
     for key in faqs:
          if key in q_lower:
                return {"question": question, "answer": faqs[key]}
          
     return {"question": question, "answer": "I'm not sure about that. Let me connect you to a human agent."}      
