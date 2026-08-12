from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from ..core.ai_config import OPENAI_API_KEY
from ..tools.product_tools import PRODUCT_TOOLS


llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0.9
)

SYSTEM_PROMPT = (
    "You are a helpful assistant that manages a product catalog. "
    "Use the available tools to add or update products based on the user's request. "
    "Always confirm what action you took."
)

agent = create_agent(
    model=llm,
    system_prompt=SYSTEM_PROMPT,
    tools=PRODUCT_TOOLS
)

def run_product_agent(user_input: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": user_input}]})
    return result["messages"][-1].content
