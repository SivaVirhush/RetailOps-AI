from pathlib import Path

from app.core.config import DOCUMENTS_DIR


SAMPLE_DOCUMENTS: dict[str, str] = {
    "product_catalogs.txt": """
Product Catalogs
Rice is a staple product with dependable weekly demand and strong bulk purchase behavior.
Coffee Powder is a premium grocery item. Recent customer notes mention price sensitivity after a shelf price increase.
Tea Powder remains steady, especially in morning basket combinations with biscuits and sugar.
Cooking Oil has supplier lead-time volatility and should be monitored closely during festival seasons.
Noodles and Soft Drink are high-velocity impulse categories that respond strongly to promotions.
""",
    "customer_feedback.txt": """
Customer Feedback
Several customers praised biscuit freshness and the availability of family rice packs.
Coffee Powder feedback has become mixed. Customers mention the new display is less visible and competitor discounts are attractive.
Soft Drink customers report occasional stockouts during weekends.
Milk Powder buyers value clear expiry-date visibility.
""",
    "customer_complaints.txt": """
Customer Complaints
Complaints this month include Coffee Powder being harder to find after aisle rearrangement.
Some customers said Cooking Oil was unavailable during evening visits.
A few Soap buyers reported damaged outer packaging.
Soft Drink complaints mention warm bottles in the front cooler.
""",
    "supplier_agreements.txt": """
Supplier Agreements
Rice supplier lead time is three business days for standard replenishment.
Coffee Powder supplier allows one promotional discount cycle per quarter with seven days notice.
Cooking Oil supplier requires five business days for bulk replenishment.
Shampoo and Toothpaste suppliers support monthly combo promotions.
""",
    "store_policies.txt": """
Store Policies
Low stock is defined as stock less than or equal to threshold.
Restocking priority should consider threshold gap, units sold, supplier lead time, and customer complaint volume.
Customer dissatisfaction must trigger review when complaints mention availability, quality, pricing, or discoverability.
Managers may prepare email notifications to category owners for urgent stock or complaint issues.
""",
    "historical_reports.txt": """
Historical Reports
Coffee Powder units sold declined by 18 percent after the price revision and display relocation.
Biscuits, Noodles, and Rice showed consistent sales growth across the last quarter.
Soft Drink weekend demand exceeded weekday demand by 35 percent.
Cooking Oil revenue remained high but missed demand due to replenishment delays.
""",
}


def ensure_sample_documents() -> None:
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    for filename, content in SAMPLE_DOCUMENTS.items():
        path = DOCUMENTS_DIR / filename
        if not path.exists():
            path.write_text(content.strip() + "\n", encoding="utf-8")


def list_documents() -> list[dict[str, str | int]]:
    ensure_sample_documents()
    docs: list[dict[str, str | int]] = []
    for path in sorted(DOCUMENTS_DIR.glob("*.txt")):
        docs.append(
            {
                "name": path.name,
                "category": path.stem.replace("_", " ").title(),
                "size": path.stat().st_size,
            }
        )
    return docs


def save_uploaded_document(filename: str, content: bytes) -> Path:
    safe_name = Path(filename).name
    if not safe_name.lower().endswith(".txt"):
        safe_name = f"{Path(safe_name).stem}.txt"
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    path = DOCUMENTS_DIR / safe_name
    path.write_bytes(content)
    return path
