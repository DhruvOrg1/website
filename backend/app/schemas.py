"""Pydantic schemas: request validation and response serialization."""

# How the schemas in this file are organised:
#
#   Base    fields shared by the create and read schemas
#   Create  body of a POST request
#   Update  body of a PATCH request, where every field is optional
#   Read    data returned by the API
#
# The length limits match the column sizes in app/models.py.

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# --------------------------------------------------------------------------- #
# Category
# --------------------------------------------------------------------------- #
# The name must be unique. app/crud.py checks this and answers with 409 Conflict
# when the name is already taken.
class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = None


# Creating a category needs no fields other than the shared ones.
class CategoryCreate(CategoryBase):
    pass


# Only the fields sent by the client are changed. app/crud.py reads them with
# `exclude_unset=True`, so a field that is left out keeps its current value.
class CategoryUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None


# The id and the two timestamps are set by the server, so they appear only in
# responses and never in a request body.
class CategoryRead(CategoryBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


# --------------------------------------------------------------------------- #
# Product
# --------------------------------------------------------------------------- #
# Price, quantity and low stock threshold cannot be negative.
class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    # Stock keeping unit: the code that identifies a product. It must be unique,
    # and app/crud.py answers with 409 Conflict when it is already in use.
    sku: str = Field(..., min_length=1, max_length=64)
    description: str | None = None
    price: float = Field(0, ge=0)
    quantity: int = Field(0, ge=0)
    # A product counts as low on stock when its quantity is at or below this
    # number.
    low_stock_threshold: int = Field(0, ge=0)
    # None means that the product does not belong to a category. Any other value
    # must be the id of an existing category.
    category_id: int | None = None


# Creating a product needs no fields other than the shared ones.
class ProductCreate(ProductBase):
    pass


# Works like CategoryUpdate: a field that is left out keeps its current value.
#
# The quantity set here replaces the current one. To add or remove a number of
# items instead, use StockAdjustment.
class ProductUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=200)
    sku: str | None = Field(None, min_length=1, max_length=64)
    description: str | None = None
    price: float | None = Field(None, ge=0)
    quantity: int | None = Field(None, ge=0)
    low_stock_threshold: int | None = Field(None, ge=0)
    category_id: int | None = None


class StockAdjustment(BaseModel):
    """Relative change to stock: positive to restock, negative to sell/remove."""

    # The result cannot go below zero. app/crud.py rejects an adjustment that
    # would remove more items than there are in stock.
    delta: int = Field(..., description="Amount to add (+) or remove (-).")
    reason: str | None = Field(None, max_length=255)


# `from_attributes` lets Pydantic read the values directly from the SQLAlchemy
# model, so the endpoints can return the model itself.
class ProductRead(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    # Calculated by the Product model from the quantity and the threshold. It is
    # not stored in the database.
    is_low_stock: bool
    created_at: datetime
    updated_at: datetime
