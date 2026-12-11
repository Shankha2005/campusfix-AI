from app.common.errors import ConflictError, NotFoundError
from app.common.validators import require_fields
from app.departments.models import Department
from app.departments.routing_rules import DEPARTMENT_SEED_DATA
from app.extensions import db


def serialize_department(department: Department) -> dict:
    return {
        "id": department.id,
        "name": department.name,
        "department_type": department.department_type,
        "description": department.description,
        "is_active": department.is_active,
        "created_at": department.created_at.isoformat() if department.created_at else None,
    }


def create_department(data: dict) -> dict:
    require_fields(data, ["name", "department_type"])

    name = data["name"].strip()

    existing = Department.query.filter_by(name=name).first()
    if existing:
        raise ConflictError(message="Department already exists")

    department = Department(
        name=name,
        department_type=data["department_type"].strip(),
        description=data.get("description"),
        is_active=bool(data.get("is_active", True)),
    )

    db.session.add(department)
    db.session.commit()

    return serialize_department(department)


def get_all_departments(active_only: bool = False) -> list[dict]:
    query = Department.query

    if active_only:
        query = query.filter_by(is_active=True)

    departments = query.order_by(Department.name.asc()).all()
    return [serialize_department(department) for department in departments]


def get_department(department_id: int) -> Department:
    department = db.session.get(Department, department_id)

    if not department:
        raise NotFoundError(message="Department not found")

    return department


def get_department_by_id(department_id: int) -> dict:
    return serialize_department(get_department(department_id))


def update_department(department_id: int, data: dict) -> dict:
    department = get_department(department_id)

    if "name" in data:
        name = data["name"].strip()
        existing = Department.query.filter(
            Department.name == name,
            Department.id != department.id,
        ).first()

        if existing:
            raise ConflictError(message="Another department with this name already exists")

        department.name = name

    if "department_type" in data:
        department.department_type = data["department_type"].strip()

    if "description" in data:
        department.description = data["description"]

    if "is_active" in data:
        department.is_active = bool(data["is_active"])

    db.session.commit()

    return serialize_department(department)


def delete_department(department_id: int) -> None:
    department = get_department(department_id)
    db.session.delete(department)
    db.session.commit()


def seed_departments() -> list[dict]:
    for department_data in DEPARTMENT_SEED_DATA:
        department = Department.query.filter_by(name=department_data["name"]).first()

        if not department:
            department = Department(
                name=department_data["name"],
                department_type=department_data["department_type"],
                description=department_data["description"],
                is_active=True,
            )
            db.session.add(department)
        else:
            department.department_type = department_data["department_type"]
            department.description = department_data["description"]
            department.is_active = True

    db.session.commit()

    return get_all_departments()