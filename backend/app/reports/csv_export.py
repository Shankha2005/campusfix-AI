import csv
from io import StringIO

from flask import make_response


def rows_to_csv_response(filename: str, headers: list[str], rows: list[list]) :
    output = StringIO()
    writer = csv.writer(output)

    writer.writerow(headers)

    for row in rows:
        writer.writerow(row)

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = f"attachment; filename={filename}"
    response.headers["Content-Type"] = "text/csv"

    return response