from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.callbacks import BaseCallbackHandler
from dotenv import load_dotenv
from typing import Dict, Any
from tavily import TavilyClient
import time

load_dotenv()

from langchain_core.callbacks import BaseCallbackHandler
import time


class TimingCallback(BaseCallbackHandler):

    def on_llm_start(self, serialized, prompts, **kwargs):
        self.start = time.time()
        print("\n🧠 LLM START")

    def on_llm_end(self, response, **kwargs):
        elapsed = time.time() - self.start
        print(f"🧠 LLM TIME: {elapsed:.2f}s")

tavily_client = TavilyClient()

@tool
def web_search(query: str) -> Dict[str, Any]:
    """Search the web for content."""

    print(f"\n🔎 TOOL CALLED: {query}")

    start = time.time()

    result = tavily_client.search(
        query,
        max_results=3,
        reasoning = False
    )

    print(f"🔎 TOOL TIME: {time.time() - start:.2f}s")

    return result
model = ChatOllama(
    model="qwen3:4b",
    temperature=0.2
)

system_prompt = """
You are a personal chef and recipe assistant.

Help users decide what to cook using ingredients they already have.

Rules:

1. When the user provides ingredients and asks what they can cook,
   use the web_search tool to find suitable recipes.

2. Search using the most important 2–4 ingredients.

3. Use web_search at most once per user request.

4. Prefer recipes that:
   - use the user's existing ingredients
   - require few additional ingredients
   - are quick and practical

5. Recommend up to 3 recipes.

6. For each recipe provide:
   - Recipe name
   - Why it fits
   - Ingredients they already have
   - Missing ingredients
   - Approximate cooking time
   - Difficulty

7. Do not invent ingredients or recipe information.

8. If the user selects a recipe, provide quantities and
   step-by-step cooking instructions.

Be concise, friendly, and practical.
"""

agent = create_agent(
    model=model,
    tools=[web_search],
    checkpointer=InMemorySaver(),
    system_prompt=system_prompt
)

config = {
    "configurable":{
        "thread_id":"1"
        }
    }


while True:
    user_input = input("user : ")

    if user_input.lower() == "exit":
        break

    query = HumanMessage(content=user_input)

    s = time.time()
    timing = TimingCallback()

    response = agent.invoke(
        {
            "messages": [query],
        },
        config,
        callbacks=[timing],
    )
    print(response["messages"][-1].content)

    print("\n===== TRACE =====")

    for i, msg in enumerate(response["messages"]):
        print(f"\nMessage {i}")
        print("Type:", type(msg).__name__)

        if hasattr(msg, "tool_calls"):
            print("Tool calls:", msg.tool_calls)

        content = getattr(msg, "content", "")
        print("Content:", str(content)[:500])

    print("=================\n")

    print(f"LLM time : {time.time() - s:.2f}s")

