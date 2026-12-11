from statistics import mean

from app.auth.services import get_current_user
from app.assignments.models import ComplaintAssignment
from app.common.constants import ComplaintStatus, Roles
from app.common.errors import ForbiddenError
from app.complaints.models import Complaint
from app.extensions import db
from app.feedback.models import Feedback
from app.reports.models import ReportLog


def ensure_report_permission() -> None:
    current_user = get_current_user()
    role_name = current_user.role.name if current_user.role else None

    if role_name not in {
        Roles.WARDEN,
        Roles.SECRETARY,
        Roles.SUPER_ADMIN,
    }:
        raise ForbiddenError(message="You do not have permission to generate reports")


def create_report_log(report_type: str) -> None:
    current_user = get_current_user()

    report_log = ReportLog(
        report_type=report_type,
        generated_by=current_user.id,
        file_path=None,
    )

    db.session.add(report_log)
    db.session.commit()


def complaint_report_rows() -> tuple[list[str], list[list]]:
    ensure_report_permission()

    complaints = Complaint.query.order_by(Complaint.created_at.desc()).all()

    headers = [
        "id",
        "title",
        "issue_type",
        "category",
        "department",
        "status",
        "priority",
        "gender_zone",
        "student_id",
        "assigned_to",
        "created_at",
        "resolved_at",
    ]

    rows = []

    for complaint in complaints:
        rows.append(
            [
                complaint.id,
                complaint.title,
                complaint.issue_type,
                complaint.category.name if complaint.category else "",
                complaint.department.name if complaint.department else "",
                complaint.status,
                complaint.priority,
                complaint.gender_zone or "",
                complaint.student_id,
                complaint.assigned_to or "",
                complaint.created_at.isoformat() if complaint.created_at else "",
                complaint.resolved_at.isoformat() if complaint.resolved_at else "",
            ]
        )

    create_report_log("complaints_csv")

    return headers, rows


def hostel_summary_rows() -> tuple[list[str], list[list]]:
    ensure_report_permission()

    complaints = Complaint.query.filter(Complaint.hostel_id.isnot(None)).all()

    summary = {}

    for complaint in complaints:
        hostel_name = complaint.hostel.name if complaint.hostel else "Unknown"
        block_name = complaint.block.block_name if complaint.block else "No Block"

        key = (hostel_name, block_name)

        if key not in summary:
            summary[key] = {
                "total": 0,
                "pending": 0,
                "resolved": 0,
                "critical": 0,
            }

        summary[key]["total"] += 1

        if complaint.status in {
            ComplaintStatus.SUBMITTED,
            ComplaintStatus.ASSIGNED,
            ComplaintStatus.IN_PROGRESS,
            ComplaintStatus.REOPENED,
            ComplaintStatus.ESCALATED,
        }:
            summary[key]["pending"] += 1

        if complaint.status in {
            ComplaintStatus.RESOLVED,
            ComplaintStatus.STUDENT_CONFIRMED,
        }:
            summary[key]["resolved"] += 1

        if complaint.priority == "Critical":
            summary[key]["critical"] += 1

    headers = [
        "hostel",
        "block",
        "total_complaints",
        "pending_complaints",
        "resolved_complaints",
        "critical_complaints",
    ]

    rows = [
        [
            hostel,
            block,
            values["total"],
            values["pending"],
            values["resolved"],
            values["critical"],
        ]
        for (hostel, block), values in summary.items()
    ]

    create_report_log("hostel_summary_csv")

    return headers, rows


def worker_performance_rows() -> tuple[list[str], list[list]]:
    ensure_report_permission()

    assignments = ComplaintAssignment.query.all()

    worker_summary = {}

    for assignment in assignments:
        worker = assignment.assigned_to_user
        worker_name = worker.name if worker else "Unknown Worker"

        if worker_name not in worker_summary:
            worker_summary[worker_name] = {
                "assigned": 0,
                "resolved": 0,
                "in_progress": 0,
            }

        worker_summary[worker_name]["assigned"] += 1

        if assignment.status == ComplaintStatus.RESOLVED:
            worker_summary[worker_name]["resolved"] += 1

        if assignment.status == ComplaintStatus.IN_PROGRESS:
            worker_summary[worker_name]["in_progress"] += 1

    headers = [
        "worker",
        "assigned_tasks",
        "resolved_tasks",
        "in_progress_tasks",
    ]

    rows = [
        [
            worker_name,
            values["assigned"],
            values["resolved"],
            values["in_progress"],
        ]
        for worker_name, values in worker_summary.items()
    ]

    create_report_log("worker_performance_csv")

    return headers, rows


def department_summary_rows() -> tuple[list[str], list[list]]:
    ensure_report_permission()

    complaints = Complaint.query.all()

    department_summary = {}

    for complaint in complaints:
        department_name = complaint.department.name if complaint.department else "Unassigned"

        if department_name not in department_summary:
            department_summary[department_name] = {
                "total": 0,
                "resolved": 0,
                "pending": 0,
                "average_feedback": [],
            }

        department_summary[department_name]["total"] += 1

        if complaint.status in {
            ComplaintStatus.RESOLVED,
            ComplaintStatus.STUDENT_CONFIRMED,
        }:
            department_summary[department_name]["resolved"] += 1
        else:
            department_summary[department_name]["pending"] += 1

        feedback = Feedback.query.filter_by(complaint_id=complaint.id).first()
        if feedback:
            department_summary[department_name]["average_feedback"].append(feedback.rating)

    headers = [
        "department",
        "total_complaints",
        "resolved_complaints",
        "pending_complaints",
        "average_feedback_rating",
    ]

    rows = []

    for department_name, values in department_summary.items():
        feedback_values = values["average_feedback"]
        avg_feedback = round(mean(feedback_values), 2) if feedback_values else ""

        rows.append(
            [
                department_name,
                values["total"],
                values["resolved"],
                values["pending"],
                avg_feedback,
            ]
        )

    create_report_log("department_summary_csv")

    return headers, rows