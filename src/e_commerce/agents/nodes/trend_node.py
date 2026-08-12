from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from ...agents.workflow_state import ProductAgentState
from ...core.ai_config import OPENAI_API_KEY
from ...core.api_config import TAVILY_API_KEY
import json

search_tool = TavilySearch(
    max_results=5,
    tavily_api_key=TAVILY_API_KEY
)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0.7
)

TREND_PROMPT = """
You are analyzing the near-term market trend for a product.

Product name: {name}

Search results from the web (news, launch announcements, price trend articles):
{search_results}

Based on the search results, respond ONLY with valid JSON in this exact shape, no other text:
{{
  "trend_summary": "<2-3 sentence summary of any relevant trend signals found>",
  "expected_direction": "price likely to drop" | "price likely to stay stable" | "price likely to rise" | "no clear signal"
}}

Rules:
- Base this only on what's in the search results — don't invent events.
- If nothing relevant is found, use "no clear signal" and say so plainly in the summary.
- Consider things like: newer model launches, seasonal sales events, supply/demand news.
"""


def trend_node(state: ProductAgentState) -> ProductAgentState:
    data = state["extracted_data"] or {}
    product_name = data["name"]

    if not product_name:
        state["trend_info"] = "Skipped - missing product name"
        return state

    search_query = f"{product_name} price trend news next launch 2026"
    results = search_tool.invoke({"query": search_query})
    results_text = json.dumps(results)[:3000]

    prompt = TREND_PROMPT.format(name=product_name, search_results=results_text)
    response = llm.invoke(prompt)
    content = str(response.content)

    try:
        parsed = json.loads(content)
        state["trend_info"] = f"{parsed['trend_summary']} (Signal: {parsed['expected_direction']})"
    except (json.JSONDecodeError, KeyError):
        state["trend_info"] = "Could not determine trend information."

    return state