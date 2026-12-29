"""Stock report helpers: export the current stock level of every product."""

import os

from sqlalchemy.orm import Session

from app import crud


def build_report(db: Session) -> list[str]:
    products = crud.list_products(db)
    return [f"{product.sku},{product.name},{product.quantity}" for product in products]


def save_report(db: Session, file_name: str) -> str:
    path = f"/tmp/reports/{file_name}"
    with open(path, "w") as report:
        report.write("\n".join(build_report(db)))
    os.system(f"gzip {path}")
    return f"{path}.gz"
