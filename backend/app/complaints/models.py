from datetime import datetime, timezone
from app.extensions import db

class ComplaintCategory(db.Model):
    __tablename__ = "complaint_categories"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(150), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    default_priority = db.Column(db.String(20), nullable=False, default="Medium")
    is_active = db.Column(db.Boolean, default=True, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    complaints = db.relationship("Complaint", back_populates="category", lazy=True)

    def __repr__(self):
        return f"<ComplaintCategory {self.name}>"


class Complaint(db.Model):
    __tablename__ = "complaints"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)

    issue_type = db.Column(db.String(50), nullable=False, index=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("complaint_categories.id"),
        nullable=True,
        index=True,
    )

    predicted_category = db.Column(db.String(150), nullable=True)
    predicted_subcategory = db.Column(db.String(150), nullable=True)

    priority = db.Column(db.String(30), nullable=False, default="Medium")
    priority_score = db.Column(db.Float, nullable=False, default=0.5)

    status = db.Column(db.String(50), nullable=False, default="Submitted", index=True)

    hostel_id = db.Column(db.Integer, db.ForeignKey("hostels.id"), nullable=True)
    block_id = db.Column(db.Integer, db.ForeignKey("hostel_blocks.id"), nullable=True)

    room_number = db.Column(db.String(30), nullable=True)
    floor = db.Column(db.Integer, nullable=True)
    location_text = db.Column(db.String(255), nullable=True)

    department_id = db.Column(
        db.Integer,
        db.ForeignKey("departments.id"),
        nullable=True,
        index=True,
    )

    assigned_to = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True,
    )

    affected_students_count = db.Column(db.Integer, nullable=False, default=1)

    is_official_request = db.Column(db.Boolean, default=False, nullable=False)
    is_safety_risk = db.Column(db.Boolean, default=False, nullable=False)

    is_duplicate = db.Column(db.Boolean, default=False, nullable=False)
    duplicate_of_id = db.Column(db.Integer, db.ForeignKey("complaints.id"), nullable=True)
    duplicate_confidence = db.Column(db.Float, nullable=True)

    gender_zone = db.Column(db.String(20), nullable=True)

    ai_summary = db.Column(db.Text, nullable=True)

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

    resolved_at = db.Column(db.DateTime, nullable=True)

    student = db.relationship("User", foreign_keys=[student_id])
    assigned_worker = db.relationship("User", foreign_keys=[assigned_to])
    category = db.relationship("ComplaintCategory", back_populates="complaints")
    hostel = db.relationship("Hostel")
    block = db.relationship("HostelBlock")
    department = db.relationship("Department")

    images = db.relationship(
        "ComplaintImage",
        back_populates="complaint",
        cascade="all, delete-orphan",
        lazy=True,
    )

    comments = db.relationship(
        "ComplaintComment",
        back_populates="complaint",
        cascade="all, delete-orphan",
        lazy=True,
    )

    status_history = db.relationship(
        "ComplaintStatusHistory",
        back_populates="complaint",
        cascade="all, delete-orphan",
        order_by="ComplaintStatusHistory.created_at.asc()",
        lazy=True,
    )

    duplicate_links = db.relationship(
        "DuplicateComplaintLink",
        foreign_keys="DuplicateComplaintLink.complaint_id",
        back_populates="complaint",
        cascade="all, delete-orphan",
        lazy=True,
    )

    __table_args__ = (
        db.CheckConstraint(
            "gender_zone IN ('boys', 'girls', 'mixed')",
            name="ck_complaints_gender_zone",
        ),
        db.CheckConstraint(
            "status IN ('Submitted', 'AI Classified', 'Routed', 'Assigned', 'In Progress', 'Waiting for Material', 'Waiting for Approval', 'Resolved', 'Student Confirmed', 'Reopened', 'Escalated', 'Rejected')",
            name="ck_complaints_status",
        ),
    )

    def __repr__(self):
        return f"<Complaint {self.id} {self.title}>"


class ComplaintImage(db.Model):
    __tablename__ = "complaint_images"

    id = db.Column(db.Integer, primary_key=True)

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    image_path = db.Column(db.String(255), nullable=False)
    image_type = db.Column(db.String(50), nullable=False, default="complaint")

    uploaded_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    complaint = db.relationship("Complaint", back_populates="images")
    uploader = db.relationship("User")

    def __repr__(self):
        return f"<ComplaintImage complaint_id={self.complaint_id}>"


class ComplaintComment(db.Model):
    __tablename__ = "complaint_comments"

    id = db.Column(db.Integer, primary_key=True)

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    comment = db.Column(db.Text, nullable=False)
    is_internal = db.Column(db.Boolean, default=False, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    complaint = db.relationship("Complaint", back_populates="comments")
    user = db.relationship("User")

    def __repr__(self):
        return f"<ComplaintComment complaint_id={self.complaint_id}>"


class ComplaintStatusHistory(db.Model):
    __tablename__ = "complaint_status_history"

    id = db.Column(db.Integer, primary_key=True)

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    old_status = db.Column(db.String(50), nullable=True)
    new_status = db.Column(db.String(50), nullable=False)

    changed_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    note = db.Column(db.Text, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    complaint = db.relationship("Complaint", back_populates="status_history")
    changed_by_user = db.relationship("User")

    def __repr__(self):
        return f"<ComplaintStatusHistory complaint_id={self.complaint_id} {self.new_status}>"


class DuplicateComplaintLink(db.Model):
    __tablename__ = "duplicate_complaint_links"

    id = db.Column(db.Integer, primary_key=True)

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    duplicate_of_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    confidence = db.Column(db.Float, nullable=False, default=0.0)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    complaint = db.relationship(
        "Complaint",
        foreign_keys=[complaint_id],
        back_populates="duplicate_links",
    )

    duplicate_of = db.relationship(
        "Complaint",
        foreign_keys=[duplicate_of_id],
    )

    def __repr__(self):
        return f"<DuplicateComplaintLink complaint_id={self.complaint_id}>"