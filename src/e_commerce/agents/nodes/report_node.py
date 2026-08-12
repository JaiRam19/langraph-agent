import json
from datetime import datetime

from langchain_openai import ChatOpenAI

from ...schemas.product_report import ProductReport
from ...agents.workflow_state import ProductAgentState
from ...core.ai_config import OPENAI_API_KEY

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0.7
)

REPORT_SYNTHESIS_PROMPT = """
You are writing a short business report about a product, based on the findings below.

Product name: {name}

Past sales history findings:
{sales_history_summary}

Market price findings:
{market_price_info}

Trend/outlook findings:
{trend_info}

Respond ONLY with valid JSON in this exact shape, no other text:
{{
  "report_about": "<short subject line, e.g. 'Price and demand outlook'>",
  "past_sales_summary": "<1-2 sentence summary based on the sales history findings given>",
  "market_trend_summary": "<1-2 sentence summary based on the market price findings given>",
  "future_outlook": "<1-2 sentence synthesis of what might happen in the next 3-6 months>",
  "recommendation": "<1 short actionable suggestion for the seller>"
}}

Only use the information given above — don't invent numbers or events not present in the findings.
"""

def product_report_node(state: ProductAgentState) -> ProductAgentState:
    data = state["extracted_data"] or {}
    name = data.get("name", "Unknown product")

    prompt = REPORT_SYNTHESIS_PROMPT.format(
        name=name,
        sales_history_summary=state.get("sales_history_summary") or "No sales history available.",
        market_price_info=state.get("market_price_info") or "No market price data available.",
        trend_info=state.get("trend_info") or "No trend data available.",
    )
    response = llm.invoke(prompt)
    content = str(response.content)

    now = datetime.now()

    try:
        parsed = json.loads(content)
        state["report"] = ProductReport(
            generated_date=now.date(),
            generated_time=now.time(),
            product_name=name,
            report_about=parsed["report_about"],
            past_sales_summary=parsed["past_sales_summary"],
            market_trend_summary=parsed["market_trend_summary"],
            future_outlook=parsed["future_outlook"],
            recommendation=parsed["recommendation"],
        )
    except (json.JSONDecodeError, KeyError):
        # fallback report using raw findings if synthesis fails
        state["report"] = ProductReport(
            generated_date=now.date(),
            generated_time=now.time(),
            product_name=name,
            report_about="Product outlook (auto-generated, synthesis unavailable)",
            past_sales_summary=state.get("sales_history_summary") or "N/A",
            market_trend_summary=state.get("market_price_info") or "N/A",
            future_outlook=state.get("trend_info") or "N/A",
            recommendation="Review findings manually.",
        )

    return state

