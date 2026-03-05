# from sqlalchemy import (
#     Column,
#     ForeignKey,
#     Integer,
#     PrimaryKeyConstraint,
#     UniqueConstraint,
# )
# from sqlalchemy.orm import relationship

from pydantic import conint
from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel
from app.models.product import Product
from app.models.user import User


class CartUpdate(SQLModel):
    quantity: conint(gt=True) | None = None


class CartBase(SQLModel):
    product_id: int = Field(index=True)
    user_id: int = Field(index=True)
    quantity: conint(gt=True) = Field(index=True)


class CartPublic(CartBase):
    id: int
    product: Product
    user: User


#     model_config = ConfigDict(from_attributes=True)


class CartList(CartBase):
    product: Product


class CartComplete(CartPublic):
    pass


class Cart(CartBase, BaseModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    product_id: int = Field(foreign_key="product.id")
    user_id: int = Field(foreign_key="user.id")

    product: Product = Relationship(back_populates="carts")
    user: User = Relationship(back_populates="carts")


# class Cart(CartBase, table=True):
#     __tablename__ = "carts"

#     id = Column(Integer, primary_key=True)
#     product_id = Column(
#         Integer,
#         ForeignKey("products.id", ondelete="CASCADE"),
#         nullable=False,
#     )
#     user_id = Column(
#         Integer,
#         ForeignKey("users.id", ondelete="CASCADE"),
#         nullable=False,
#     )
#     quantity = Column(Integer, nullable=False)

#     PrimaryKeyConstraint("id")
#     UniqueConstraint("product_id", "user_id")

#     product = relationship("Product", back_populates="carts")
#     user = relationship("User", back_populates="carts")
