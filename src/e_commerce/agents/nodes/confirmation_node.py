from langgraph.types import interrupt

from ...agents.workflow_state import ProductAgentState


def product_price_confirmation_node(state: ProductAgentState) -> ProductAgentState:
    if not state.get("price_flagged_low"):
        state["price_confirmed"] = True
        return state

    # pause the graph here and surface this question back to the caller
    user_response = interrupt(
        {
            "question": (
                f"Heads up — the price you entered looks lower than current market listings. "
                f"{state.get('market_price_info', '')} "
                f"Do you want to proceed with this price, or enter a new one?"
            ),
            "current_price": state["extracted_data"].get("price")
        }
    )

    # execution resumes here once the user responds, with their reply in user_response
    if isinstance(user_response, dict) and "new_price" in user_response:
        state["extracted_data"]["price"] = user_response["new_price"]
        state["price_confirmed"] = False   # will loop back through market_price_node again to re-check
    else:
        state["price_confirmed"] = True    # user confirmed, proceed as-is

    return state