from ...agents.workflow_state import ProductAgentState
from ...core.database import SessionLocal
from ...schemas.product import ProductCreate, ProductUpdate
from ...services.product_service import product_service


def action_node(state: ProductAgentState) -> ProductAgentState:
    data = state["extracted_data"] or {}
    db = SessionLocal()

    try:
        if state["intent"] == "add_product":
            product = ProductCreate(
                name=data["name"],
                description=data["description"] or "",
                price=data["price"],
                category=data["category"],
                quantity=data["quantity"],
            )

            result = product_service.add_product(db, product)
            state["action_result"] = (
                f"Added '{result.name}' (id {result.id}) — "
                f"price ₹{result.price:,.2f}, quantity {result.quantity}, category {result.category}."
            )
        elif state["intent"] == "update_product":
            product_id = state.get("existing_product_id") or data.get("product_id")
            existing = product_service.get_product_by_id(db, product_id)

            update_data = ProductUpdate(
                name=data.get("name") or existing.name,
                description=data.get("description") or existing.description,
                price=data["price"] if data.get("price") is not None else existing.price,
                category=data.get("category") or existing.category,
                quantity=data["quantity"] if data.get("quantity") is not None else existing.quantity,
            )
            result = product_service.update_product(db, product_id, update_data)
            state["action_result"] = (
                f"Updated '{result.name}' (id {result.id}) — "
                f"price ₹{result.price:,.2f}, quantity {result.quantity}."
            )
        else:
            state["action_result"] = None

    finally:
        db.close()

    return state

