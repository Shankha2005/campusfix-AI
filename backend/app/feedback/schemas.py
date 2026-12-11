def serialize_user_basic(user):
    if not user:
        return None

    role_name = user.role.name if user.role else None

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": role_name,
    }


def serialize_feedback(feedback):
    return {
        "id": feedback.id,
        "complaint_id": feedback.complaint_id,
        "student": serialize_user_basic(feedback.student),
        "rating": feedback.rating,
        "comment": feedback.comment,
        "issue_resolved": feedback.issue_resolved,
        "worker_behavior_rating": feedback.worker_behavior_rating,
        "created_at": feedback.created_at.isoformat() if feedback.created_at else None,
    }