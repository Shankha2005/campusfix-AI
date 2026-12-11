from datetime import datetime, timezone

from app.extensions import db


class Feedback(db.Model):
    __tablename__ = "feedback"

    id = db.Column(db.Integer, primary_key=True)

    complaint_id = db.Column(
        db.Integer,
        db.ForeignKey("complaints.id"),
        nullable=False,
        index=True,
    )

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text, nullable=True)

    issue_resolved = db.Column(db.Boolean, nullable=False, default=True)
    worker_behavior_rating = db.Column(db.Integer, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    complaint = db.relationship("Complaint")
    student = db.relationship("User")

    __table_args__ = (
        db.UniqueConstraint(
            "complaint_id",
            "student_id",
            name="uq_feedback_complaint_student",
        ),
    )

    def __repr__(self):
        return f"<Feedback complaint_id={self.complaint_id} rating={self.rating}>"