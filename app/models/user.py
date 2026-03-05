# from sqlalchemy import (
#     TIMESTAMP,
#     Boolean,
#     Column,
#     Integer,
#     PrimaryKeyConstraint,
#     Text,
#     sql,
# )
# from sqlalchemy.ext.associationproxy import association_proxy
# from sqlalchemy.orm import relationship

# from app.config.constants import CASCADE_ALL_DELETE
# from app.models.base_model import BaseModel


# class User(BaseModel):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True)
#     matricule = Column(Text, nullable=False)
#     first_name = Column(Text, nullable=False)
#     last_name = Column(Text, nullable=False)
#     email = Column(Text, nullable=False)
#     is_pro = Column(Boolean, nullable=False, default=False)
#     last_connection_at = Column(TIMESTAMP)
#     legals_at = Column(TIMESTAMP)
#     legals_version = Column(Text)
#     PrimaryKeyConstraint("id")

#     admin = relationship("Admin", back_populates="user", cascade=CASCADE_ALL_DELETE)
#     shops = relationship("Shop", back_populates="user", cascade=CASCADE_ALL_DELETE)
#     shop_members = relationship(
#         "ShopMember", back_populates="members", cascade=CASCADE_ALL_DELETE
#     )
#     wishes = relationship("Wish", back_populates="user", cascade=CASCADE_ALL_DELETE)
#     carts = relationship("Cart", back_populates="user", cascade=CASCADE_ALL_DELETE)

#     shop_ids = association_proxy("shop_members", "shop_ids")

from datetime import datetime
from typing import Annotated

from pydantic import EmailStr, StringConstraints, confloat, model_validator
from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel


class UserBase(SQLModel):
    matricule: Annotated[
        str, StringConstraints(min_length=1, strip_whitespace=True)
    ] = Field(
        # examples=["matricule_company"],
        index=True
    )
    first_name: Annotated[
        str,
        StringConstraints(
            min_length=2,
            pattern=r"^[a-zA-ZÀ-ÿ]+([ '-]{1}[a-zA-ZÀ-ÿ]+)*$",
            strip_whitespace=True,
        ),
    ] = Field(
        # examples=["Prénom"],
        description="The firstname of the user. The firstnam will be titlelize in the database.",
        index=True,
    )
    last_name: Annotated[
        str,
        StringConstraints(
            min_length=2,
            pattern=r"^[a-zA-ZÀ-ÿ]+([ '-]{1}[a-zA-ZÀ-ÿ]+)*$",
            strip_whitespace=True,
            to_upper=True,
        ),
    ] = Field(
        # examples=["Nom d'Famille"],
        description="The lastname of the user. Turn all characters in uppercase in the database.",
        index=True,
    )
    email: Annotated[
        EmailStr,
        StringConstraints(
            to_lower=True,
            strip_whitespace=True,
        ),
    ] = Field(
        # examples=["prenom.nom@gmail.com"],
        description="The email of the user.",
        index=True,
    )
    is_pro: bool = Field(default=False, index=True)


class UserPublic(UserBase):
    id: int
    legals_version: str | None = None
    legals_at: datetime | None = None
    last_connection_at: datetime | None = None
    # model_config = ConfigDict(from_attributes=True)


class UserComplete(UserPublic):
    admin: list = []
    shop_ids: list[int] = []
    is_admin: bool = Field(
        default=False,
        # examples=[False],
        description="The flag to know if user is admin or not.",
    )

    @model_validator(mode="after")
    @classmethod
    def populate_is_admin(cls, user):
        user.is_admin = len(user.admin) > 0
        return user


class User(UserBase, BaseModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    legals_version: str | None = Field(default=None, index=True)
    legals_version: datetime | None = Field(default=None, index=True)
    last_connection_at: datetime | None = Field(default=None, index=True)

    admin: list["Admin"] = Relationship(back_populates="user", cascade_delete=True)
    shops: list["Shop"] = Relationship(back_populates="user", cascade_delete=True)
    shop_members: list["ShopMember"] = Relationship(
        back_populates="user", cascade_delete=True
    )
    wishes: list["Wish"] = Relationship(back_populates="user", cascade_delete=True)
    carts: list["Cart"] = Relationship(back_populates="user", cascade_delete=True)
