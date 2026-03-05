# from sqlalchemy import Column, ForeignKey, Integer, PrimaryKeyConstraint, Text
# from sqlalchemy.orm import relationship

# from app.config.constants import CASCADE_ALL_DELETE
# from app.models.base_model import BaseModel


# class Wish(BaseModel):
#     __tablename__ = "wishes"

#     id = Column(Integer, primary_key=True)
#     name = Column(Text, nullable=False)
#     description = Column(Text, nullable=True)
#     user_id = Column(
#         Integer,
#         ForeignKey("users.id", ondelete="CASCADE"),
#         nullable=False,
#     )

#     PrimaryKeyConstraint("id")

#     user = relationship("User", back_populates="wishes")

from typing import Annotated

from pydantic import StringConstraints, confloat
from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel
from app.models.user import User


class WishUpdate(SQLModel):
    name: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = None
    description: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = None


class WishBase(SQLModel):
    name: Annotated[str, StringConstraints(min_length=1, strip_whitespace=True)] = (
        Field(index=True)
    )
    user_id: int = Field(index=True)
    description: Annotated[
        str | None, StringConstraints(min_length=1, strip_whitespace=True)
    ] = Field(default=None, index=True)


class WishPublic(WishBase):
    id: int
    user: User
    # model_config = ConfigDict(from_attributes=True)


class WishComplete(WishBase):
    product_ids: list[int] = []


class Wish(WishBase, BaseModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", ondelete="CASCADE")

    user: User = Relationship(back_populates="wishes")
