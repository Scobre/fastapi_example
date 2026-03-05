from sqlalchemy import Column, PrimaryKeyConstraint, String

from app.models.base_model import BaseModel


class AlembicVersion(BaseModel):
    __tablename__ = "alembic_version"

    version_num = Column(String, primary_key=True)
    PrimaryKeyConstraint("version_num")


from sqlmodel import Field, Relationship, SQLModel

from app.models.base_model import BaseModel
from app.models.user import User


class AlembicVersion(SQLModel, table=True):
    version_num: str = Field(primary_key=True)
