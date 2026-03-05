# from sqlalchemy import (
#     Column,
#     ForeignKey,
#     Integer,
#     PrimaryKeyConstraint,
#     UniqueConstraint,
# )
# from sqlalchemy.ext.associationproxy import association_proxy
# from sqlalchemy.orm import relationship

# from app.models.base_model import BaseModel


# class ShopMember(BaseModel):
#     __tablename__ = "shop_members"

#     shop_id = Column(
#         Integer,
#         ForeignKey("shops.id", ondelete="CASCADE"),
#         primary_key=True,
#     )
#     user_id = Column(
#         Integer,
#         ForeignKey("users.id", ondelete="CASCADE"),
#         primary_key=True,
#     )

#     PrimaryKeyConstraint("shop_id", "user_id")
#     UniqueConstraint("shop_id", "user_id")

#     shops = relationship("Shop", back_populates="members")
#     members = relationship("User", back_populates="shop_members")

#     shop_ids = association_proxy("shops", "id")
#     user_ids = association_proxy("members", "id")

from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel
from app.models.shop import Shop
from app.models.user import User


class ShopMemberBase(SQLModel):
    shop_id: int = Field(index=True)
    user_id: int = Field(index=True)


class ShopMember(SQLModel, BaseModel, table=True):
    shop_id: int | None = Field(
        default=None, primary_key=True, foreign_key="shop.id", ondelete="CASCADE"
    )
    user_id: int | None = Field(
        default=None, primary_key=True, foreign_key="user.id", ondelete="CASCADE"
    )

    shop: Shop = Relationship(back_populates="members")
    user: User = Relationship(back_populates="shop_members")
