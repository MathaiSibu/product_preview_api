# Import FastAPI to create API endpoints
from fastapi import FastAPI

# Import BaseModel and Field for data validation
from pydantic import BaseModel, Field


# Create the FastAPI application
app = FastAPI(title="Product Preview API")


# Input model: validates product information
class ProductCreate(BaseModel):

    # Title is required and must contain 1 to 60 characters
    title: str = Field(..., min_length=1, max_length=60)

    # Price is required and must be greater than zero
    price: float = Field(..., gt=0)

    # Category is optional and defaults to None
    category: str | None = None

    # Product is in stock by default
    in_stock: bool = True


# Output model: defines the API response
class ProductRead(BaseModel):

    # Demo product ID
    id: int

    title: str
    price: float
    category: str | None = None
    in_stock: bool = True


# POST endpoint to preview product information
@app.post("/products/preview", response_model=ProductRead)
def preview_product(product: ProductCreate):

    # Create a preview response without saving data
    return ProductRead(
        id=1,
        title=product.title,
        price=product.price,
        category=product.category,
        in_stock=product.in_stock
    )