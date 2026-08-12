from ...agents.workflow_state import ProductAgentState


def respond_node(state: ProductAgentState) -> ProductAgentState:
    if state["intent"] == "unclear":
        state[
            "reply"] = "I couldn't understand what you'd like to do. Try something like: 'add 10 units of iPhone 16 Pro priced at 129999, category Electronics'."
        return state

    if state.get("validation_errors"):
        errors_text = "; ".join(state["validation_errors"])
        state["reply"] = f"I couldn't process that — {errors_text}. Could you provide the missing/correct details?"
        return state

    reply_parts = [state.get("action_result") or "No action was taken."]

    if state.get("similar_product_names"):
        names = ", ".join(state["similar_product_names"])
        reply_parts.append(
            f"Note: found similar existing product(s) in the catalog: {names}. Let me know if you meant to update one of those instead.")

    if state.get("report"):
        r = state["report"]
        reply_parts.append(
            f"\n\n📊 Report — {r.report_about}\n"
            f"Past sales: {r.past_sales_summary}\n"
            f"Market trend: {r.market_trend_summary}\n"
            f"Outlook: {r.future_outlook}\n"
            f"Recommendation: {r.recommendation}"
        )

    state["reply"] = " ".join(reply_parts)
    return state