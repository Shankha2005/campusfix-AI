from app.common.constants import VALID_HOSTEL_GENDER_TYPES
from app.common.errors import ConflictError, NotFoundError, ValidationError
from app.common.validators import require_fields
from app.extensions import db
from app.hostels.models import Hostel, HostelBlock, Room
from app.hostels.seed_data import HOSTEL_SEED_DATA


def serialize_hostel(hostel: Hostel, include_blocks: bool = True) -> dict:
    data = {
        "id": hostel.id,
        "name": hostel.name,
        "gender_type": hostel.gender_type,
        "description": hostel.description,
        "created_at": hostel.created_at.isoformat() if hostel.created_at else None,
    }

    if include_blocks:
        data["blocks"] = [serialize_block(block) for block in hostel.blocks]

    return data


def serialize_block(block: HostelBlock) -> dict:
    return {
        "id": block.id,
        "hostel_id": block.hostel_id,
        "block_name": block.block_name,
        "gender_type": block.gender_type,
        "floors": block.floors,
        "created_at": block.created_at.isoformat() if block.created_at else None,
    }


def serialize_room(room: Room) -> dict:
    return {
        "id": room.id,
        "hostel_id": room.hostel_id,
        "block_id": room.block_id,
        "room_number": room.room_number,
        "floor": room.floor,
        "capacity": room.capacity,
        "is_active": room.is_active,
    }


def validate_gender_type(gender_type: str) -> None:
    if gender_type not in VALID_HOSTEL_GENDER_TYPES:
        allowed = ", ".join(sorted(VALID_HOSTEL_GENDER_TYPES))
        raise ValidationError(message=f"Invalid gender_type. Allowed values: {allowed}")


def create_hostel(data: dict) -> dict:
    require_fields(data, ["name", "gender_type"])
    validate_gender_type(data["gender_type"])

    existing = Hostel.query.filter_by(name=data["name"].strip()).first()
    if existing:
        raise ConflictError(message="Hostel already exists")

    hostel = Hostel(
        name=data["name"].strip(),
        gender_type=data["gender_type"],
        description=data.get("description"),
    )

    db.session.add(hostel)
    db.session.commit()

    return serialize_hostel(hostel)


def get_all_hostels() -> list[dict]:
    hostels = Hostel.query.order_by(Hostel.name.asc()).all()
    return [serialize_hostel(hostel) for hostel in hostels]


def get_hostel(hostel_id: int) -> Hostel:
    hostel = db.session.get(Hostel, hostel_id)

    if not hostel:
        raise NotFoundError(message="Hostel not found")

    return hostel


def get_hostel_by_id(hostel_id: int) -> dict:
    return serialize_hostel(get_hostel(hostel_id))


def update_hostel(hostel_id: int, data: dict) -> dict:
    hostel = get_hostel(hostel_id)

    if "gender_type" in data:
        validate_gender_type(data["gender_type"])
        hostel.gender_type = data["gender_type"]

    if "name" in data:
        new_name = data["name"].strip()
        existing = Hostel.query.filter(Hostel.name == new_name, Hostel.id != hostel.id).first()

        if existing:
            raise ConflictError(message="Another hostel with this name already exists")

        hostel.name = new_name

    if "description" in data:
        hostel.description = data["description"]

    db.session.commit()

    return serialize_hostel(hostel)


def delete_hostel(hostel_id: int) -> None:
    hostel = get_hostel(hostel_id)
    db.session.delete(hostel)
    db.session.commit()


def create_block(hostel_id: int, data: dict) -> dict:
    hostel = get_hostel(hostel_id)

    require_fields(data, ["block_name", "gender_type"])
    validate_gender_type(data["gender_type"])

    block_name = data["block_name"].strip()

    existing = HostelBlock.query.filter_by(
        hostel_id=hostel.id,
        block_name=block_name,
    ).first()

    if existing:
        raise ConflictError(message="Block already exists for this hostel")

    block = HostelBlock(
        hostel_id=hostel.id,
        block_name=block_name,
        gender_type=data["gender_type"],
        floors=int(data.get("floors", 4)),
    )

    db.session.add(block)
    db.session.commit()

    return serialize_block(block)


def get_blocks_for_hostel(hostel_id: int) -> list[dict]:
    hostel = get_hostel(hostel_id)
    blocks = HostelBlock.query.filter_by(hostel_id=hostel.id).order_by(HostelBlock.block_name.asc()).all()
    return [serialize_block(block) for block in blocks]


def seed_hostels() -> list[dict]:
    for hostel_data in HOSTEL_SEED_DATA:
        hostel = Hostel.query.filter_by(name=hostel_data["name"]).first()

        if not hostel:
            hostel = Hostel(
                name=hostel_data["name"],
                gender_type=hostel_data["gender_type"],
                description=hostel_data["description"],
            )
            db.session.add(hostel)
            db.session.flush()
        else:
            hostel.gender_type = hostel_data["gender_type"]
            hostel.description = hostel_data["description"]

        for block_data in hostel_data["blocks"]:
            block = HostelBlock.query.filter_by(
                hostel_id=hostel.id,
                block_name=block_data["block_name"],
            ).first()

            if not block:
                block = HostelBlock(
                    hostel_id=hostel.id,
                    block_name=block_data["block_name"],
                    gender_type=block_data["gender_type"],
                    floors=block_data["floors"],
                )
                db.session.add(block)
            else:
                block.gender_type = block_data["gender_type"]
                block.floors = block_data["floors"]

    db.session.commit()

    return get_all_hostels()


def detect_gender_zone(hostel_id: int, block_id: int | None = None) -> str:
    """
    Detect gender zone for a complaint/issue location.

    Block gender overrides hostel gender when block_id is provided.
    This is important for Aryabhatta Block C, which is girls-only.
    """

    if block_id:
        block = db.session.get(HostelBlock, block_id)
        if not block:
            raise NotFoundError(message="Hostel block not found")
        return block.gender_type

    hostel = get_hostel(hostel_id)
    return hostel.gender_type