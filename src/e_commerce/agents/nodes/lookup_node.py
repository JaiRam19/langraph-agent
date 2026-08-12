from ..workflow_state import ProductAgentState
from ...core.database import SessionLocal
from ...schemas.agent import AgentChatResponse
from ...models.product import Product

def product_lookup_node(state: ProductAgentState) -> ProductAgentState:

    product_name = state["extracted_data"].get("name") if state["extracted_data"] else None

    if not product_name:
        # no name extracted — can't look anything up, treat as not found
        state["product_exists"] = False
        state["existing_product_id"] = None
        state["similar_product_names"] = []
        return state

    db = SessionLocal()

    try:
        exact_match = db.query(Product).filter(Product.name.ilike(product_name)).first()

        if exact_match:
            state["product_exists"] = True
            state["existing_product_id"] = exact_match.id
            state["similar_product_names"] = []

            # override: if user said "add" but product already exists exactly, treat as update
            if state["intent"] == "add_product":
                state["intent"] = "update_product"

        else:
            state["product_exists"] = False
            state["existing_product_id"] = None

            # not an exact match — look for partial matches to suggest instead
            partial_matches = db.query(Product).filter(Product.name.ilike(product_name)).all()
            state["similar_product_names"] = [p.name for p in partial_matches]

    finally:
        db.close()

    return state
