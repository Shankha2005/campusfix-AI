from datetime import datetime, timezone

from app.extensions import db


class ReportLog(db.Model):
    __tablename__ = "report_logs"

    id = db.Column(db.Integer, primary_key=True)

    report_type = db.Column(db.String(120), nullable=False)

    generated_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    file_path = db.Column(db.String(255), nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    user = db.relationship("User")

    def __repr__(self):
        return f"<ReportLog {self.report_type}>"