from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    price: float = Field(..., ge=0)


class ProductCreate(ProductBase):
    category_id: int
    seller_id: int


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    price: float | None = Field(default=None, ge=0)
    category_id: int | None = None
    seller_id: int | None = None


class ProductResponse(ProductBase):
    id: int
    category_id: int
    seller_id: int

    model_config = ConfigDict(from_attributes=True)
