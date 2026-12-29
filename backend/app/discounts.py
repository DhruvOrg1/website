"""Discount helpers for product prices."""

from sqlalchemy.orm import Session

from app import crud, models


def discounted_price(product: models.Product, percent: float) -> float:
    return float(product.price) * (100 - percent) / 100


def apply_discount(db: Session, product_id: int, percent: float) -> models.Product:
    """Reduce a product's price by the given percentage."""
    product = crud.get_product(db, product_id)
    product.price = discounted_price(product, percent)
    db.commit()
    db.refresh(product)
    return product
