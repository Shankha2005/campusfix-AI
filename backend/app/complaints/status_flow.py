from app.common.constants import ComplaintStatus


ALL_COMPLAINT_STATUSES = {
    ComplaintStatus.SUBMITTED,
    ComplaintStatus.AI_CLASSIFIED,
    ComplaintStatus.ROUTED,
    ComplaintStatus.ASSIGNED,
    ComplaintStatus.IN_PROGRESS,
    ComplaintStatus.WAITING_FOR_MATERIAL,
    ComplaintStatus.WAITING_FOR_APPROVAL,
    ComplaintStatus.RESOLVED,
    ComplaintStatus.STUDENT_CONFIRMED,
    ComplaintStatus.REOPENED,
    ComplaintStatus.ESCALATED,
    ComplaintStatus.REJECTED,
}

ALLOWED_TRANSITIONS = {
    ComplaintStatus.SUBMITTED: {
        ComplaintStatus.AI_CLASSIFIED,
        ComplaintStatus.ROUTED,
        ComplaintStatus.ASSIGNED,
        ComplaintStatus.ESCALATED,
        ComplaintStatus.REJECTED,
    },
    ComplaintStatus.AI_CLASSIFIED: {
        ComplaintStatus.ROUTED,
        ComplaintStatus.ASSIGNED,
        ComplaintStatus.ESCALATED,
        ComplaintStatus.REJECTED,
    },
    ComplaintStatus.ROUTED: {
        ComplaintStatus.ASSIGNED,
        ComplaintStatus.ESCALATED,
        ComplaintStatus.REJECTED,
    },
    ComplaintStatus.ASSIGNED: {
        ComplaintStatus.IN_PROGRESS,
        ComplaintStatus.ESCALATED,
        ComplaintStatus.REJECTED,
    },
    ComplaintStatus.IN_PROGRESS: {
        ComplaintStatus.WAITING_FOR_MATERIAL,
        ComplaintStatus.WAITING_FOR_APPROVAL,
        ComplaintStatus.RESOLVED,
        ComplaintStatus.ESCALATED,
    },
    ComplaintStatus.WAITING_FOR_MATERIAL: {
        ComplaintStatus.IN_PROGRESS,
        ComplaintStatus.RESOLVED,
        ComplaintStatus.ESCALATED,
    },
    ComplaintStatus.WAITING_FOR_APPROVAL: {
        ComplaintStatus.IN_PROGRESS,
        ComplaintStatus.RESOLVED,
        ComplaintStatus.ESCALATED,
    },
    ComplaintStatus.RESOLVED: {
        ComplaintStatus.STUDENT_CONFIRMED,
        ComplaintStatus.REOPENED,
    },
    ComplaintStatus.REOPENED: {
        ComplaintStatus.ASSIGNED,
        ComplaintStatus.IN_PROGRESS,
        ComplaintStatus.ESCALATED,
    },
    ComplaintStatus.ESCALATED: {
        ComplaintStatus.ASSIGNED,
        ComplaintStatus.IN_PROGRESS,
        ComplaintStatus.RESOLVED,
        ComplaintStatus.REJECTED,
    },
    ComplaintStatus.REJECTED: set(),
    ComplaintStatus.STUDENT_CONFIRMED: set(),
}


def is_valid_status(status: str) -> bool:
    return status in ALL_COMPLAINT_STATUSES


def can_transition(old_status: str, new_status: str) -> bool:
    if old_status == new_status:
        return True

    allowed_next = ALLOWED_TRANSITIONS.get(old_status, set())
    return new_status in allowed_next