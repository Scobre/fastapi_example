# from sqlalchemy import Column, Float, ForeignKey, Integer, PrimaryKeyConstraint, Text
# from sqlalchemy.ext.associationproxy import association_proxy
# from sqlalchemy.orm import relationship

# from app.config.constants import CASCADE_ALL_DELETE
# from app.models.base_model import BaseModel


# class Product(BaseModel):
#     __tablename__ = "products"

#     id = Column(Integer, primary_key=True)
#     name = Column(Text, nullable=False)
#     price = Column(Float, nullable=False)
#     description = Column(Text, nullable=True)
#     shop_id = Column(
#         Integer,
#         ForeignKey("shops.id", ondelete="CASCADE"),
#         nullable=False,
#     )

#     PrimaryKeyConstraint("id")

#     shop = relationship("Shop", back_populates="products")
#     carts = relationship("Cart", back_populates="product", cascade=CASCADE_ALL_DELETE)

#     user_id = association_proxy("shop", "user_id")
#     user_ids = association_proxy("shop", "user_ids")
from typing import Annotated

from pydantic import StringConstraints, confloat
from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel

# from app.models.product import Product
from app.models.shop import Shop


class ProductUpdate(SQLModel):
    name: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = None
    price: confloat(gt=True) | None = None
    description: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = None


class ProductBase(SQLModel):
    name: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = (
        Field(index=True)
    )
    shop_id: int = Field(index=True)
    price: confloat(gt=True) = Field(index=True)
    description: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = Field(default=None, index=True)


class ProductPublic(ProductBase):
    id: int
    shop: Shop


#     model_config = ConfigDict(from_attributes=True)


# class ProductList(ProductBase):
#     product: Product


class ProductComplete(ProductPublic):
    pass


class Product(ProductBase, BaseModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    shop_id: int = Field(foreign_key="shop.id", ondelete="CASCADE")

    shop: Shop = Relationship(back_populates="products")
    carts: list["Cart"] = Relationship(back_populates="product", cascade_delete=True)
