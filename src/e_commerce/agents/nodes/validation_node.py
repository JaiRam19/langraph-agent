

from ...agents.workflow_state import ProductAgentState


def product_validation_node(state: ProductAgentState) -> ProductAgentState:
    data = state["extracted_data"] or {}

    errors = []

    name = data.get("name")
    price = data.get("price")
    quantity = data.get("quantity")
    category = data.get("category")

    if not name:
        errors.append("Product name is missing.")

    if price is None:
        errors.append("Price is missing.")
    elif price <= 0:
        errors.append("Price must be greater than zero.")

    if quantity is None:
        errors.append("Quantity is missing.")
    elif quantity <= 0:
        errors.append("Quantity must be greater than zero.")

    if not category:
        errors.append("Category is missing.")

    # update-specific check: must have a target product id
    if state["intent"] == "update_product" and not data.get("product_id") and not state.get("existing_product_id"):
        errors.append("Could not determine which product to update.")

    state["validation_errors"] = errors
    return state