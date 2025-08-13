from typing import List
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Table, ForeignKey, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

favorites_characters = Table(
    "favorites_characters",
    db.Model.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("character_id", ForeignKey("characters.id"), primary_key=True),
)

favorites_vehicles = Table(
    "favorites_vehicles",
    db.Model.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("vehicle_id", ForeignKey("vehicles.id"), primary_key=True),
)

favorites_planets = Table(
    "favorites_planets",
    db.Model.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("planet_id", ForeignKey("planets.id"), primary_key=True),
)


class User(db.Model):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)

    favorite_characters: Mapped[List["Characters"]] = relationship(
        "Characters",
        secondary=favorites_characters,
        back_populates="favorite_by_users"
    )

    favorite_vehicles: Mapped[List["Vehicles"]] = relationship(
        "Vehicles",
        secondary=favorites_vehicles,
        back_populates="favorite_by_users"
    )

    favorite_planets: Mapped[List["Planets"]] = relationship(
        "Planets",
        secondary=favorites_planets,
        back_populates="favorite_by_users"
    )

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "favorite_characters": [c.serialize() for c in self.favorite_characters],
            "favorite_vehicles": [v.serialize() for v in self.favorite_vehicles],
            "favorite_planets": [p.serialize() for p in self.favorite_planets]
        }


class Characters(db.Model):
    __tablename__ = "characters"
    id: Mapped[int] = mapped_column(primary_key=True)
    image: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)

    favorite_by_users: Mapped[List["User"]] = relationship(
        "User",
        secondary=favorites_characters,
        back_populates="favorite_characters"
    )

    def serialize(self):
        return {
            "id": self.id,
            "image": self.image,
            "description": self.description
        }


class Vehicles(db.Model):
    __tablename__ = "vehicles"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    type_of_vehicle: Mapped[str] = mapped_column(String(255), nullable=False)

    favorite_by_users: Mapped[List["User"]] = relationship(
        "User",
        secondary=favorites_vehicles,
        back_populates="favorite_vehicles"
    )

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "type_of_vehicle": self.type_of_vehicle
        }


class Planets(db.Model):
    __tablename__ = "planets"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    climate: Mapped[str] = mapped_column(String(255), nullable=False)
    population: Mapped[str] = mapped_column(String(255), nullable=False)

    favorite_by_users: Mapped[List["User"]] = relationship(
        "User",
        secondary=favorites_planets,
        back_populates="favorite_planets"
    )

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "population": self.population
        }
