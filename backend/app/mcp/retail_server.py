import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from app.db.database import list_products, low_stock_products, update_product
from app.rag.vector_store import rag_context


mcp = FastMCP("Retail MCP Server")


@mcp.tool()
def get_inventory(search: str | None = None) -> str:
    """Return inventory records from SQLite, including low-stock analysis."""
    products = list_products(search)
    payload = {
        "products": products,
        "low_stock": low_stock_products(),
        "count": len(products),
    }
    return json.dumps(payload)


@mcp.tool()
def update_inventory(product_id: int, stock: int | None = None, threshold: int | None = None) -> str:
    """Update stock or threshold for one product in SQLite."""
    product = update_product(product_id=product_id, stock=stock, threshold=threshold)
    return json.dumps({"updated": product})


@mcp.tool()
def search_documents(query: str, top_k: int = 5) -> str:
    """Search the FAISS vector store using OpenAI embeddings and semantic ranking."""
    return json.dumps(rag_context(query=query, top_k=top_k))


@mcp.tool()
def send_email(to: str, subject: str, body: str) -> str:
    """Prepare an email notification payload for later Nodemailer delivery."""
    payload: dict[str, Any] = {
        "status": "Notification Prepared",
        "provider": "Nodemailer placeholder",
        "to": to,
        "subject": subject,
        "body": body,
        "env_required": ["EMAIL_USER", "EMAIL_APP_PASSWORD"],
    }
    return json.dumps(payload)


@mcp.tool()
def generate_report(topic: str = "retail operations") -> str:
    """Generate a structured retail report from SQLite inventory data."""
    products = list_products()
    low_stock = low_stock_products()
    revenue = sum(product["price"] * product["units_sold"] for product in products)
    top_sellers = sorted(products, key=lambda item: item["units_sold"], reverse=True)[:5]
    payload = {
        "topic": topic,
        "summary": {
            "product_count": len(products),
            "estimated_revenue": round(revenue, 2),
            "low_stock_count": len(low_stock),
        },
        "top_sellers": top_sellers,
        "low_stock": low_stock,
        "recommendations": [
            "Prioritize replenishment for items below threshold.",
            "Review Coffee Powder pricing, display placement, and promotional timing.",
            "Use weekend demand patterns for Soft Drink replenishment planning.",
        ],
    }
    return json.dumps(payload)


if __name__ == "__main__":
    mcp.run()
