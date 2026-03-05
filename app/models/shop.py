# from sqlalchemy import Column, ForeignKey, Integer, PrimaryKeyConstraint, Text
# from sqlalchemy.ext.associationproxy import association_proxy
# from sqlalchemy.orm import relationship

# from app.config.constants import CASCADE_ALL_DELETE
# from app.models.base_model import BaseModel


# class Shop(BaseModel):
#     __tablename__ = "shops"

#     id = Column(Integer, primary_key=True)
#     name = Column(Text, nullable=False)
#     description = Column(Text, nullable=True)
#     user_id = Column(
#         Integer,
#         ForeignKey("users.id", ondelete="CASCADE"),
#         nullable=False,
#     )

#     PrimaryKeyConstraint("id")

#     user = relationship("User", back_populates="shops")
#     products = relationship(
#         "Product", back_populates="shop", cascade=CASCADE_ALL_DELETE
#     )
#     members = relationship(
#         "ShopMember", back_populates="shops", cascade=CASCADE_ALL_DELETE
#     )

#     user_ids = association_proxy("members", "user_ids")

from typing import Annotated

from pydantic import StringConstraints, confloat
from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel
from app.models.user import User


class ShopUpdate(SQLModel):
    name: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = None
    description: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = None


class ShopBase(SQLModel):
    name: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = (
        Field(index=True)
    )
    user_id: int = Field(index=True)
    description: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = Field(default=None, index=True)


class ShopPublic(ShopBase):
    id: int
    user: User


#     model_config = ConfigDict(from_attributes=True)


# class ShopList(ShopBase):
#     product: Shop


class ShopComplete(ShopPublic):
    product_ids: list[int] = []


class Shop(ShopBase, BaseModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", ondelete="CASCADE")

    user: User = Relationship(back_populates="shops")
    products: list["Product"] = Relationship(back_populates="shop", cascade_delete=True)
    members: list["ShopMember"] = Relationship(
        back_populates="shop", cascade_delete=True
    )
