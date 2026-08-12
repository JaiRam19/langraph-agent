from fastapi import APIRouter
from langgraph.types import Command
import uuid
from ..agents.product_graph import product_graph
from ..agents.product_agent import run_product_agent
from ..schemas.agent import AgentChatRequest, AgentChatResponse

agent_router = APIRouter(prefix="/agents/product", tags=["Product Agent"])


@agent_router.post("/", response_model=AgentChatResponse)
def chat_with_product_agent(request: AgentChatRequest):
    if request.thread_id:
        thread_id = request.thread_id
        config = {"configurable": {"thread_id": thread_id}}
        result = product_graph.invoke(Command(resume={"new_price": _extract_number(request.prompt)}), config=config)
    else:
        # fresh conversation
        thread_id = str(uuid.uuid4())
        config = {"configurable": {"thread_id": thread_id}}
        result = product_graph.invoke({"user_input": request.prompt}, config=config)

        # LangGraph returns __interrupt__ in the result when paused mid-graph
        if "__interrupt__" in result:
            interrupt_data = result["__interrupt__"][0].value
            return AgentChatResponse(
                response=interrupt_data["question"],
                thread_id=thread_id,
                awaiting_input=True,
            )

    return AgentChatResponse(
            response=result["reply"],
            thread_id=thread_id,
            awaiting_input=False,
        )



def _extract_number(text: str) -> float:
    import re
    match = re.search(r"\d[\d,]*(?:\.\d+)?", text)   # must START with a digit, not just contain digits/commas
    if match:
        try:
            return float(match.group().replace(",", ""))
        except ValueError:
            pass
    return 0.0

