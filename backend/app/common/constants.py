class Roles:
    STUDENT = "student"
    WARDEN = "warden"
    WORKER = "worker"
    SECRETARY = "secretary"
    SUPER_ADMIN = "super_admin"


class Gender:
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class HostelGenderType:
    BOYS = "boys"
    GIRLS = "girls"
    MIXED = "mixed"


class WorkerAccessType:
    BOYS_HOSTEL = "boys_hostel"
    GIRLS_HOSTEL = "girls_hostel"
    ALL = "all"


class IssueType:
    HOSTEL = "hostel"
    SPORTS = "sports"
    LOST_FOUND = "lost_found"
    MESS = "mess"
    TRANSPORT = "transport"
    NETWORK = "network"
    SECURITY = "security"
    GENERAL = "general"


class ComplaintStatus:
    SUBMITTED = "Submitted"
    AI_CLASSIFIED = "AI Classified"
    ROUTED = "Routed"
    ASSIGNED = "Assigned"
    IN_PROGRESS = "In Progress"
    WAITING_FOR_MATERIAL = "Waiting for Material"
    WAITING_FOR_APPROVAL = "Waiting for Approval"
    RESOLVED = "Resolved"
    STUDENT_CONFIRMED = "Student Confirmed"
    REOPENED = "Reopened"
    ESCALATED = "Escalated"
    REJECTED = "Rejected"


class Priority:
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


VALID_ROLES = {
    Roles.STUDENT,
    Roles.WARDEN,
    Roles.WORKER,
    Roles.SECRETARY,
    Roles.SUPER_ADMIN,
}

VALID_GENDERS = {
    Gender.MALE,
    Gender.FEMALE,
    Gender.OTHER,
}

VALID_HOSTEL_GENDER_TYPES = {
    HostelGenderType.BOYS,
    HostelGenderType.GIRLS,
    HostelGenderType.MIXED,
}

VALID_WORKER_ACCESS_TYPES = {
    WorkerAccessType.BOYS_HOSTEL,
    WorkerAccessType.GIRLS_HOSTEL,
    WorkerAccessType.ALL,
}

VALID_ISSUE_TYPES = {
    IssueType.HOSTEL,
    IssueType.SPORTS,
    IssueType.LOST_FOUND,
    IssueType.MESS,
    IssueType.TRANSPORT,
    IssueType.NETWORK,
    IssueType.SECURITY,
    IssueType.GENERAL,
}