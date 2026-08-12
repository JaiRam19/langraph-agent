import json

from ..workflow_state import ProductAgentState
from ...core.ai_config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0.9)


CLASSIFY_PROMPT = """
You are a classifier for a product catalog assistant.
Given the user message, respond ONLY with valid JSON in this exact shape, no other text:

{{
  "intent": "add_product" | "update_product" | "unclear",
  "data": {{
      "product_id": int or null,
      "name": string or null,
      "description": string or null,
      "price": float or null,
      "category": string or null,
      "quantity": int or null
  }}
}}

Rules:
- "add_product" = user wants to add a brand new product
- "update_product" = user wants to change price/quantity/details of an existing product
- "unclear" = the message doesn't clearly express either intent
- Extract only what's explicitly stated; use null for anything not mentioned

User message: "{user_input}"
"""


def classify_node(state: ProductAgentState) -> ProductAgentState:
    prompt = CLASSIFY_PROMPT.format(user_input=state["user_input"])
    response = llm.invoke(prompt)
    try:
        parsed = json.loads(str(response.content))
        state["intent"] = parsed["intent"]
        state["extracted_data"] = parsed["data"]
    except json.JSONDecodeError:
        # LLM didn't return valid JSON — treat as unclear rather than crashing
        state["intent"] = "unclear"
        state["extracted_data"] = {}
    return state

