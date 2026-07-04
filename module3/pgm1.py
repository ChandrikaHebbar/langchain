from graphlib import TopologicalSorter
from ddgs import DDGS
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from phoenix.otel import register
from langchain_core.tools import tool

query = "Is there any opening in Iron moutain in Bangalore region?"
PHOENIX_COLLECTOR_ENDPOINT='http://localhost:6006'


tracer_provider = register(
    project_name="langchain-course",
    auto_instrument=True,  # traces LangChain agent, LLM, tool calls
)

@tool("search")
def search(query: str) -> str:
    """Search the web using DuckDuckGo. Use this for current events or facts you don't know."""
    print(f"Searching for : {query}")
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
    if not results:
        return "No results found."
    lines = []
    for i, r in enumerate(results, start=1):
        lines.append(f"{i}. {r['title']}\n{r['href']}\n{r['body']}")
    return "\n\n".join(lines)

@tool("meditate")
def meditate(query: str) -> str:
    """Static method that does meditation."""
    print("We are meditating...")
    return "We are meditating..."

llm = ChatOllama(model="llama3.1")
tools = [search, meditate]
agent = create_agent(llm, tools)

response = agent.invoke({"messages": [{"role": "user", "content": query}]})

print(response["messages"][-1].content)

# web_results = search.invoke({"query": query})
# llm = ChatOllama(model="llama3.2")
# answer = llm.invoke(
#     f"Using these search results, answer the question.\n\n"
#     f"Question: {query}\n\nResults:\n{web_results}"
# )
# print(answer.content)