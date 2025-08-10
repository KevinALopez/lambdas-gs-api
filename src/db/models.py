from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.sql import text
import json

class Base(DeclarativeBase):
    pass

# Define a Owner table
class Equipment(Base):
    __tablename__ = "equipment"

    id = Column("id", UUID, primary_key=True, default=text("gen_random_uuid()"))
    name = Column("name", String(), nullable=False)
    rarity = Column("rarity", Integer(), nullable=False)
    location = Column("location", String(), nullable=True, default=None)
    type_name = Column("type_name", String(), nullable=True, default=None)
    type_image = Column("type_image", String(), nullable=True, default=None)
    element = Column("element", String(), nullable=True, default=None)
    hp = Column("hp", Integer(), nullable=True, default=None)
    defense = Column("def", Integer(), nullable=True, default=None)
    attack = Column("attack", Integer(), nullable=True, default=None)
    skill_description = Column("skill_description", String(), nullable=True, default=None)
    skill_cooldown = Column("skill_cooldown", Integer(), nullable=True, default=None)
    skill_break = Column("skill_break", Integer(), nullable=True, default=None)
    passive_effects = Column("passive_effects", String(), nullable=True, default=None)
    lore = Column("lore", String(), nullable=True, default=None)
    images_url = Column("images_url", String(), nullable=True, default=None)
    tags = Column("tags", String(), nullable=True, default=None)
