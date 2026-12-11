from datetime import datetime, timezone

from app.extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)

    role_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)

    phone = db.Column(db.String(20), nullable=True)
    gender = db.Column(db.String(20), nullable=True)

    is_active = db.Column(db.Boolean, default=True, nullable=False)

    token_version = db.Column(db.Integer, default=0, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    role = db.relationship("Role", back_populates="users")
    student_profile = db.relationship(
        "StudentProfile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )
    staff_profile = db.relationship(
        "StaffProfile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        db.CheckConstraint(
            "gender IN ('male', 'female', 'other')",
            name="ck_users_gender",
        ),
    )

    def __repr__(self):
        return f"<User {self.email}>"


class StudentProfile(db.Model):
    __tablename__ = "student_profiles"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True,
    )

    roll_number = db.Column(db.String(50), nullable=True)

    hostel_id = db.Column(db.Integer, db.ForeignKey("hostels.id"), nullable=True)
    block_id = db.Column(db.Integer, db.ForeignKey("hostel_blocks.id"), nullable=True)

    room_number = db.Column(db.String(30), nullable=True)
    year = db.Column(db.String(30), nullable=True)
    department_name = db.Column(db.String(120), nullable=True)

    user = db.relationship("User", back_populates="student_profile")

    def __repr__(self):
        return f"<StudentProfile user_id={self.user_id}>"


class StaffProfile(db.Model):
    __tablename__ = "staff_profiles"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True,
    )

    staff_type = db.Column(db.String(80), nullable=True)
    secretary_type = db.Column(db.String(50), nullable=True)

    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=True)
    allowed_hostel_gender = db.Column(db.String(50), nullable=True)
    assigned_hostel_id = db.Column(db.Integer, db.ForeignKey("hostels.id"), nullable=True)

    is_available = db.Column(db.Boolean, default=True, nullable=False)

    user = db.relationship("User", back_populates="staff_profile")

    __table_args__ = (
        db.CheckConstraint(
            "allowed_hostel_gender IN ('boys_hostel', 'girls_hostel', 'all_access', 'boys', 'girls', 'mixed', 'both', 'all')",
            name="ck_staff_allowed_hostel_gender",
        ),
    )

    def __repr__(self):
        return f"<StaffProfile user_id={self.user_id}>"