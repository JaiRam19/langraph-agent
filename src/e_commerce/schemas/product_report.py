from pydantic import BaseModel
from datetime import date, time


class ProductReport(BaseModel):
    generated_date: date              # date the report was generated
    generated_time: time              # time the report was generated
    product_name: str                 # which product this report is about
    report_about: str                 # short subject line, e.g. "Price trend and sales outlook"
    past_sales_summary: str           # summary of internal sales history findings
    market_trend_summary: str         # summary of external web trend findings
    future_outlook: str                # LLM's synthesis of what might happen next (3-6 months)
    recommendation: str                # actionable suggestion, e.g. "consider holding price steady"