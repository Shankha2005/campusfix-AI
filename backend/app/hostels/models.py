from datetime import datetime, timezone

from app.extensions import db


class Hostel(db.Model):
    __tablename__ = "hostels"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), unique=True, nullable=False, index=True)
    gender_type = db.Column(db.String(20), nullable=False, default="boys")
    description = db.Column(db.Text, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    blocks = db.relationship(
        "HostelBlock",
        back_populates="hostel",
        cascade="all, delete-orphan",
        lazy=True,
    )

    rooms = db.relationship(
        "Room",
        back_populates="hostel",
        cascade="all, delete-orphan",
        lazy=True,
    )

    def __repr__(self):
        return f"<Hostel {self.name}>"


class HostelBlock(db.Model):
    __tablename__ = "hostel_blocks"

    id = db.Column(db.Integer, primary_key=True)

    hostel_id = db.Column(
        db.Integer,
        db.ForeignKey("hostels.id"),
        nullable=False,
        index=True,
    )

    block_name = db.Column(db.String(80), nullable=False)
    gender_type = db.Column(db.String(20), nullable=False, default="boys")
    floors = db.Column(db.Integer, nullable=False, default=4)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    hostel = db.relationship("Hostel", back_populates="blocks")

    rooms = db.relationship(
        "Room",
        back_populates="block",
        cascade="all, delete-orphan",
        lazy=True,
    )

    __table_args__ = (
        db.UniqueConstraint("hostel_id", "block_name", name="uq_hostel_block_name"),
    )

    def __repr__(self):
        return f"<HostelBlock {self.block_name} hostel_id={self.hostel_id}>"


class Room(db.Model):
    __tablename__ = "rooms"

    id = db.Column(db.Integer, primary_key=True)

    hostel_id = db.Column(
        db.Integer,
        db.ForeignKey("hostels.id"),
        nullable=False,
        index=True,
    )

    block_id = db.Column(
        db.Integer,
        db.ForeignKey("hostel_blocks.id"),
        nullable=True,
        index=True,
    )

    room_number = db.Column(db.String(50), nullable=False)
    floor = db.Column(db.Integer, nullable=True)
    capacity = db.Column(db.Integer, nullable=False, default=1)
    is_active = db.Column(db.Boolean, default=True, nullable=False)

    hostel = db.relationship("Hostel", back_populates="rooms")
    block = db.relationship("HostelBlock", back_populates="rooms")

    __table_args__ = (
        db.UniqueConstraint(
            "hostel_id",
            "block_id",
            "room_number",
            name="uq_hostel_block_room",
        ),
    )

    def __repr__(self):
        return f"<Room {self.room_number}>"