from datetime import datetime, timezone

from app.extensions import db


class LostFoundItem(db.Model):
    __tablename__ = "lost_found_items"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    item_type = db.Column(db.String(100), nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)

    color = db.Column(db.String(80), nullable=True)
    location = db.Column(db.String(255), nullable=False)

    lost_or_found = db.Column(db.String(20), nullable=False, index=True)

    image_path = db.Column(db.String(255), nullable=True)

    date_lost_or_found = db.Column(db.Date, nullable=True)

    status = db.Column(db.String(50), nullable=False, default="Open", index=True)

    matched_item_id = db.Column(
        db.Integer,
        db.ForeignKey("lost_found_items.id"),
        nullable=True,
    )

    match_confidence = db.Column(db.Float, nullable=True)

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    user = db.relationship("User", foreign_keys=[user_id])
    matched_item = db.relationship("LostFoundItem", remote_side=[id])

    claims = db.relationship(
        "LostFoundClaim",
        back_populates="item",
        cascade="all, delete-orphan",
        lazy=True,
    )

    def __repr__(self):
        return f"<LostFoundItem {self.lost_or_found} {self.title}>"


class LostFoundClaim(db.Model):
    __tablename__ = "lost_found_claims"

    id = db.Column(db.Integer, primary_key=True)

    item_id = db.Column(
        db.Integer,
        db.ForeignKey("lost_found_items.id"),
        nullable=False,
        index=True,
    )

    claimant_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    claim_note = db.Column(db.Text, nullable=False)

    status = db.Column(db.String(50), nullable=False, default="Pending", index=True)

    reviewed_by = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True,
    )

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

    item = db.relationship("LostFoundItem", back_populates="claims")
    claimant = db.relationship("User", foreign_keys=[claimant_id])
    reviewer = db.relationship("User", foreign_keys=[reviewed_by])

    def __repr__(self):
        return f"<LostFoundClaim item_id={self.item_id} claimant_id={self.claimant_id}>"