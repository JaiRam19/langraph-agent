from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI

from ..workflow_state import ProductAgentState
from ...core.api_config import TAVILY_API_KEY
from ...core.ai_config import OPENAI_API_KEY
import json
search_tool = TavilySearch(max_results=5, tavily_api_key=TAVILY_API_KEY)

llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY, temperature=0.7)

PRICE_COMPARE_PROMPT = """
You are comparing a user-entered product price against current market listings.

Product name: {name}
User-entered price (INR): {price}

Search results from the web (Amazon/Flipkart/other retailers):
{search_results}

Based on the search results, respond ONLY with valid JSON in this exact shape, no other text:
{{
  "market_price_summary": "<1-2 sentence summary of what prices you found and where>",
  "is_price_low": true or false
}}

Rules:
- If search results don't clearly show a comparable market price, set "is_price_low" to false and say so in the summary.
- "is_price_low" should be true only if the user's price is notably below what similar listings show (e.g. more than ~15-20% lower).
- Consider search_results that are related to only india and compare prices in INR (Indian currency)
"""

def product_market_price_node(state: ProductAgentState) -> ProductAgentState:
    data = state["extracted_data"] or {}
    name = data.get("name")
    price = data.get("price")

    if not name or price is None:
        state["market_price_info"] = "Skipped — missing product name or price."
        state["price_flagged_low"] = False
        return state

    search_query = f"{name} price in India Amazon, Flipkart or official website"
    search_results = search_tool.invoke(search_query)
    results_text = json.dumps(search_results)[:3000]  # cap length to keep prompt reasonable

    prompt = PRICE_COMPARE_PROMPT.format(name=name, price=price, search_results=results_text)
    response = llm.invoke(prompt)
    content = str(response.content)

    try:
        parsed = json.loads(content)
        state["market_price_info"] = parsed["market_price_summary"]
        state["price_flagged_low"] = parsed["is_price_low"]
    except (json.JSONDecodeError, KeyError):
        # if comparison fails, don't block the flow — just skip the low-price warning
        state["market_price_info"] = "Could not determine market price comparison."
        state["price_flagged_low"] = False

    return state