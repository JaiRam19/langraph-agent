from ...models.sales_history import SalesHistory
from ...agents.workflow_state import ProductAgentState
from ...core.database import SessionLocal


def product_sales_history_node(state: ProductAgentState) -> ProductAgentState:
    product_id = state.get("existing_product_id") or (state["extracted_data"] or {}).get("product_id")
    new_quantity = (state["extracted_data"] or {}).get("quantity")

    if not product_id:
        state["sales_history_summary"] = "No matching product to check history for."
        return state

    db = SessionLocal()

    try:
        records = (
            db.query(SalesHistory)
            .filter(SalesHistory.product_id == product_id)
            .order_by(SalesHistory.sale_date.desc())
            .all()
        )

    finally:
        db.close()

    if not records:
        state["sales_history_summary"] = "No past sales history found for this product."
        return state

    total_sold = sum(r.quantity_sold for r in records)
    avg_monthly = total_sold / len(records)
    avg_price = sum(r.sold_price for r in records) / len(records)

    summary = (
        f"Over the last {len(records)} months, this product sold an average of "
        f"{avg_monthly:.1f} units/month (total {total_sold}), at an average price of ₹{avg_price:,.2f}."
    )

    if new_quantity is not None:
        if new_quantity > avg_monthly * 3:
            summary += (
                f" Note: the new quantity ({new_quantity}) is significantly higher than typical monthly sales — "
                f"consider whether this aligns with expected demand."
            )
        elif new_quantity < avg_monthly * 0.3:
            summary += (
                f" Note: the new quantity ({new_quantity}) is much lower than typical monthly sales — "
                f"this may lead to frequent restocking."
            )

    state["sales_history_summary"] = summary
    return state
