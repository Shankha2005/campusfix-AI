from datetime import datetime, timezone

from app.extensions import db


class ComplaintAssignment(db.Model):
    __tablename__ = "complaint_assignments"

    id = db.Column(db.Integer, primary_key=True)

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    assigned_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    assigned_to = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    department_id = db.Column(
        db.Integer,
        db.ForeignKey("departments.id"),
        nullable=True,
        index=True,
    )

    assignment_note = db.Column(db.Text, nullable=True)

    status = db.Column(db.String(50), nullable=False, default="Assigned")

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

    complaint = db.relationship("Complaint")
    assigned_by_user = db.relationship("User", foreign_keys=[assigned_by])
    assigned_to_user = db.relationship("User", foreign_keys=[assigned_to])
    department = db.relationship("Department")

    def __repr__(self):
        return f"<ComplaintAssignment complaint_id={self.complaint_id} assigned_to={self.assigned_to}>"