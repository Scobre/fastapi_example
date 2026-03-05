# from sqlalchemy import Column, ForeignKey, Integer, PrimaryKeyConstraint
# from sqlalchemy.orm import relationship

# from app.models.base_model import BaseModel


# class Admin(BaseModel):
#     __tablename__ = "admins"

#     user_id = Column(
#         Integer,
#         ForeignKey("users.id", ondelete="CASCADE"),
#         primary_key=True,
#         unique=True,
#     )

#     PrimaryKeyConstraint("user_id")

#     user = relationship("User", back_populates="admin")


from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel
from app.models.user import User


class Admin(SQLModel, BaseModel, table=True):
    user_id: int = Field(primary_key=True, foreign_key="user.id", ondelete="CASCADE")

    user: User = Relationship(back_populates="admin")
