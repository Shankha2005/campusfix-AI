from app.common.constants import Roles
from app.extensions import db
from app.roles.models import Role


DEFAULT_ROLES = [
    {
        "name": Roles.STUDENT,
        "description": "Student user who can submit and track issues",
    },
    {
        "name": Roles.WARDEN,
        "description": "Hostel warden who manages hostel complaints and requests",
    },
    {
        "name": Roles.WORKER,
        "description": "Maintenance worker who resolves assigned tasks",
    },
    {
        "name": Roles.SECRETARY,
        "description": "Department secretary or admin for SWB, sports, mess, network, transport, or security",
    },
    {
        "name": Roles.SUPER_ADMIN,
        "description": "System administrator with complete access",
    },
]


def serialize_role(role: Role) -> dict:
    return {
        "id": role.id,
        "name": role.name,
        "description": role.description,
        "created_at": role.created_at.isoformat() if role.created_at else None,
    }


def seed_default_roles() -> list[Role]:
    created_roles = []

    for role_data in DEFAULT_ROLES:
        role = Role.query.filter_by(name=role_data["name"]).first()

        if not role:
            role = Role(
                name=role_data["name"],
                description=role_data["description"],
            )
            db.session.add(role)
            created_roles.append(role)

    db.session.commit()

    return Role.query.order_by(Role.id.asc()).all()


def get_all_roles() -> list[dict]:
    roles = Role.query.order_by(Role.id.asc()).all()
    return [serialize_role(role) for role in roles]