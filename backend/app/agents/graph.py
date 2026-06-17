import asyncio
from collections.abc import AsyncIterator
from typing import Any, TypedDict

from langgraph.graph import END, StateGraph

from app.agents.llm import complete
from app.agents.trace import TraceEvent, add_trace
from app.mcp.client import RetailMCPClient


class RetailAgentState(TypedDict, total=False):
    query: str
    intent: str
    inventory: dict[str, Any]
    customer: dict[str, Any]
    knowledge: dict[str, Any]
    sales: dict[str, Any]
    final_response: str
    recommendations: list[str]
    report_summary: dict[str, Any]
    traces: list[TraceEvent]
    _trace_queue: asyncio.Queue[TraceEvent]


async def manager_agent(state: RetailAgentState) -> RetailAgentState:
    add_trace(state, "Manager Agent", "activated")
    fallback = "Retail operations query requiring inventory, customer, knowledge, and sales analysis."
    state["intent"] = complete(
        "You classify retail operations questions for a multi-agent AI system.",
        f"Summarize the user's intent in one sentence: {state['query']}",
        fallback,
    )
    add_trace(state, "Manager Agent", "delegating to Inventory, Customer, Knowledge, and Sales agents")
    return state


async def inventory_agent(state: RetailAgentState) -> RetailAgentState:
    add_trace(state, "Inventory Agent", "checking stock")
    add_trace(state, "MCP Tool", "called: get_inventory()")
    inventory = await RetailMCPClient().call_tool("get_inventory", {"search": None})
    state["inventory"] = inventory
    low_stock = inventory.get("low_stock", [])
    state.setdefault("recommendations", [])
    for product in low_stock[:4]:
        gap = product["threshold"] - product["stock"]
        state["recommendations"].append(
            f"Restock {product['product_name']}: current stock {product['stock']} is {gap} below threshold."
        )
    return state


async def customer_agent(state: RetailAgentState) -> RetailAgentState:
    add_trace(state, "Customer Agent", "analyzing feedback and complaints")
    add_trace(state, "MCP Tool", "called: search_documents()")
    docs = await RetailMCPClient().call_tool(
        "search_documents",
        {"query": f"customer complaints dissatisfaction {state['query']}", "top_k": 4},
    )
    state["customer"] = docs
    query_lower = state["query"].lower()
    if any(term in query_lower for term in ["complaint", "drop", "dissatisfied", "stockout", "unavailable"]):
        add_trace(state, "MCP Tool", "called: send_email()")
        email = await RetailMCPClient().call_tool(
            "send_email",
            {
                "to": "category-manager@example.com",
                "subject": "Retail intelligence notification",
                "body": f"Review customer concern related to: {state['query']}",
            },
        )
        state["customer"]["notification"] = email
    return state


async def knowledge_agent(state: RetailAgentState) -> RetailAgentState:
    add_trace(state, "Knowledge Agent", "searching documents")
    add_trace(state, "MCP Tool", "called: search_documents()")
    state["knowledge"] = await RetailMCPClient().call_tool(
        "search_documents",
        {"query": state["query"], "top_k": 5},
    )
    add_trace(state, "Knowledge Agent", "completed semantic ranking")
    return state


async def sales_agent(state: RetailAgentState) -> RetailAgentState:
    add_trace(state, "Sales Agent", "generating report")
    add_trace(state, "MCP Tool", "called: generate_report()")
    report = await RetailMCPClient().call_tool("generate_report", {"topic": state["query"]})
    state["sales"] = report
    state["report_summary"] = report.get("summary", {})
    state.setdefault("recommendations", []).extend(report.get("recommendations", []))
    return state


async def final_manager_agent(state: RetailAgentState) -> RetailAgentState:
    add_trace(state, "Manager Agent", "aggregating results")
    evidence = {
        "intent": state.get("intent"),
        "low_stock": state.get("inventory", {}).get("low_stock", [])[:5],
        "knowledge": state.get("knowledge", {}).get("results", [])[:3],
        "customer": state.get("customer", {}).get("results", [])[:3],
        "sales_summary": state.get("report_summary", {}),
    }
    fallback = (
        "Analysis complete. The strongest operational signals are low-stock risk, customer feedback patterns, "
        "and sales movement. Review the recommendations and supporting report summary for next actions."
    )
    state["final_response"] = complete(
        "You are the Manager Agent for an AI retail intelligence platform. Produce concise, actionable business analysis.",
        f"User query: {state['query']}\nEvidence: {evidence}",
        fallback,
    )
    add_trace(state, "Manager Agent", "final response generated")
    return state


def build_graph():
    graph = StateGraph(RetailAgentState)
    graph.add_node("manager_agent", manager_agent)
    graph.add_node("inventory_agent", inventory_agent)
    graph.add_node("customer_agent", customer_agent)
    graph.add_node("knowledge_agent", knowledge_agent)
    graph.add_node("sales_agent", sales_agent)
    graph.add_node("final_manager_agent", final_manager_agent)
    graph.set_entry_point("manager_agent")
    graph.add_edge("manager_agent", "inventory_agent")
    graph.add_edge("inventory_agent", "customer_agent")
    graph.add_edge("customer_agent", "knowledge_agent")
    graph.add_edge("knowledge_agent", "sales_agent")
    graph.add_edge("sales_agent", "final_manager_agent")
    graph.add_edge("final_manager_agent", END)
    return graph.compile()


async def run_retail_graph(query: str) -> RetailAgentState:
    app = build_graph()
    initial_state: RetailAgentState = {"query": query, "traces": [], "recommendations": []}
    return await app.ainvoke(initial_state)


async def stream_retail_graph(query: str) -> AsyncIterator[dict[str, Any]]:
    app = build_graph()
    queue: asyncio.Queue[TraceEvent] = asyncio.Queue()
    initial_state: RetailAgentState = {
        "query": query,
        "traces": [],
        "recommendations": [],
        "_trace_queue": queue,
    }
    task = asyncio.create_task(app.ainvoke(initial_state))

    while not task.done():
        try:
            event = await asyncio.wait_for(queue.get(), timeout=0.15)
            yield {"type": "trace", "data": event}
        except TimeoutError:
            continue

    result = await task
    while not queue.empty():
        yield {"type": "trace", "data": queue.get_nowait()}
    result.pop("_trace_queue", None)
    yield {"type": "result", "data": result}
