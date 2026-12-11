def serialize_category(category):
    if not category:
        return None

    return {
        "id": category.id,
        "name": category.name,
        "description": category.description,
        "default_priority": category.default_priority,
        "is_active": category.is_active,
    }


def serialize_department(department):
    if not department:
        return None

    return {
        "id": department.id,
        "name": department.name,
        "department_type": department.department_type,
    }


def serialize_hostel(hostel):
    if not hostel:
        return None

    return {
        "id": hostel.id,
        "name": hostel.name,
        "gender_type": hostel.gender_type,
    }


def serialize_block(block):
    if not block:
        return None

    return {
        "id": block.id,
        "block_name": block.block_name,
        "gender_type": block.gender_type,
    }


def serialize_user_basic(user):
    if not user:
        return None

    role = user.role.name if user.role else None

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": role,
    }


def serialize_complaint_summary(complaint):
    return {
        "id": complaint.id,
        "title": complaint.title,
        "description": complaint.description,
        "issue_type": complaint.issue_type,
        "status": complaint.status,
        "priority": complaint.priority,
        "priority_score": complaint.priority_score,
        "predicted_category": complaint.predicted_category,
        "predicted_subcategory": complaint.predicted_subcategory,
        "category": serialize_category(complaint.category),
        "department": serialize_department(complaint.department),
        "hostel": serialize_hostel(complaint.hostel),
        "block": serialize_block(complaint.block),
        "room_number": complaint.room_number,
        "floor": complaint.floor,
        "location_text": complaint.location_text,
        "gender_zone": complaint.gender_zone,
        "is_official_request": complaint.is_official_request,
        "is_safety_risk": complaint.is_safety_risk,
        "is_duplicate": complaint.is_duplicate,
        "duplicate_of_id": complaint.duplicate_of_id,
        "duplicate_confidence": complaint.duplicate_confidence,
        "affected_students_count": complaint.affected_students_count,
        "student": serialize_user_basic(complaint.student),
        "assigned_worker": serialize_user_basic(complaint.assigned_worker),
        "created_at": complaint.created_at.isoformat() if complaint.created_at else None,
        "updated_at": complaint.updated_at.isoformat() if complaint.updated_at else None,
        "resolved_at": complaint.resolved_at.isoformat() if complaint.resolved_at else None,
    }


def serialize_complaint_detail(complaint):
    data = serialize_complaint_summary(complaint)

    data["comments"] = [
        {
            "id": comment.id,
            "comment": comment.comment,
            "is_internal": comment.is_internal,
            "user": serialize_user_basic(comment.user),
            "created_at": comment.created_at.isoformat() if comment.created_at else None,
        }
        for comment in complaint.comments
    ]

    data["images"] = [
        {
            "id": image.id,
            "image_path": image.image_path,
            "image_type": image.image_type,
            "uploaded_by": image.uploaded_by,
            "created_at": image.created_at.isoformat() if image.created_at else None,
        }
        for image in complaint.images
    ]

    data["status_history"] = [
        {
            "id": history.id,
            "old_status": history.old_status,
            "new_status": history.new_status,
            "changed_by": serialize_user_basic(history.changed_by_user),
            "note": history.note,
            "created_at": history.created_at.isoformat() if history.created_at else None,
        }
        for history in complaint.status_history
    ]

    return data