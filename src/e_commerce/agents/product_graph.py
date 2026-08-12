from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, END

from .nodes.classify_node import classify_node
from .nodes.lookup_node import product_lookup_node
from .nodes.validation_node import product_validation_node
from .nodes.research_node import product_market_price_node
from .nodes.confirmation_node import product_price_confirmation_node
from .nodes.trend_node import trend_node
from .nodes.history_trend_node import product_sales_history_node
from .nodes.report_node import product_report_node
from .nodes.action_node import action_node
from .nodes.respond_node import respond_node
from ..agents.workflow_state import ProductAgentState


def route_after_validation(state: ProductAgentState) -> str:
    if state["intent"] == "unclear" or state.get("validation_errors"):
        return "respond"
    if state["intent"] == "add_product":
        return "market_price"
    return "sales_history"

def route_after_price_confirmation(state: ProductAgentState) -> str:
    if state.get("price_confirmed"):
        return "trend"
    return "market_price"


# --- build the graph ---
graph = StateGraph(ProductAgentState)# type: ignore

graph.add_node("classify", classify_node)# type: ignore
graph.add_node("lookup", product_lookup_node) # type: ignore
graph.add_node("validation", product_validation_node) # type: ignore
graph.add_node("market_price", product_market_price_node) # type: ignore
graph.add_node("price_confirmation", product_price_confirmation_node) # type: ignore
graph.add_node("trend", trend_node) # type: ignore
graph.add_node("sales_history", product_sales_history_node) # type: ignore
graph.add_node("report", product_report_node) # type: ignore
graph.add_node("action", action_node) # type: ignore
graph.add_node("respond", respond_node) # type: ignore


graph.set_entry_point("classify")
graph.add_edge("classify", "lookup")
graph.add_edge("lookup", "validation")

graph.add_conditional_edges("validation", route_after_validation, {
    "respond": "respond",
    "market_price": "market_price",
    "sales_history": "sales_history",
})

graph.add_edge("market_price", "price_confirmation")

graph.add_conditional_edges("price_confirmation", route_after_price_confirmation, {
    "trend": "trend",
    "market_price": "market_price",
})

graph.add_edge("trend", "report")
graph.add_edge("sales_history", "report")
graph.add_edge("report", "action")
graph.add_edge("action", "respond")
graph.add_edge("respond", END)

# checkpointer required for interrupt()/resume to work across requests
checkpointer = MemorySaver()
product_graph = graph.compile(checkpointer=checkpointer)


