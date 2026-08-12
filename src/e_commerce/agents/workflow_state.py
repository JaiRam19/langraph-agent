from typing import TypedDict, Optional
from ..schemas.product_report import ProductReport


class ProductAgentState(TypedDict):
    # input
    user_input: str                        # raw message from user

    # classification
    intent: Optional[str]                  # "add_product" | "update_product" | "unclear"
    extracted_data: Optional[dict]         # name, price, quantity, category, description, product_id

    # lookup
    product_exists: Optional[bool]         # does this product already exist in DB?
    existing_product_id: Optional[int]     # id of matched product, if found
    similar_product_names: Optional[list[str]]  # <-- new: partial matches to suggest, when exact match fails

    # validation
    validation_errors: Optional[list[str]] # list of validation problems, empty if valid

    # market price check
    market_price_info: Optional[str]       # raw findings from Tavily search
    price_flagged_low: Optional[bool]      # True if price looks below market
    price_confirmed: Optional[bool]        # True once user confirms low price is intentional

    # trend analysis
    trend_info: Optional[str]              # findings about future price/demand trend

    # sales history (for updates)
    sales_history_summary: Optional[str]   # summary of past sales for this product

    # report
    report: Optional[ProductReport]        # final combined report text

    # output
    action_result: Optional[str]           # raw result string from DB action
    reply: Optional[str]                   # final natural-language reply to user