from flask import Blueprint
from flask_jwt_extended import jwt_required

from app.reports.csv_export import rows_to_csv_response
from app.reports.services import (
    complaint_report_rows,
    department_summary_rows,
    hostel_summary_rows,
    worker_performance_rows,
)


reports_bp = Blueprint("reports", __name__, url_prefix="/api/reports")


@reports_bp.get("/complaints.csv")
@jwt_required()
def complaints_csv():
    headers, rows = complaint_report_rows()
    return rows_to_csv_response("complaints.csv", headers, rows)


@reports_bp.get("/hostel-summary.csv")
@jwt_required()
def hostel_summary_csv():
    headers, rows = hostel_summary_rows()
    return rows_to_csv_response("hostel-summary.csv", headers, rows)


@reports_bp.get("/worker-performance.csv")
@jwt_required()
def worker_performance_csv():
    headers, rows = worker_performance_rows()
    return rows_to_csv_response("worker-performance.csv", headers, rows)


@reports_bp.get("/department-summary.csv")
@jwt_required()
def department_summary_csv():
    headers, rows = department_summary_rows()
    return rows_to_csv_response("department-summary.csv", headers, rows)