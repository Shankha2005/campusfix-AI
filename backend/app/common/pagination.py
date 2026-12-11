from flask import request

DEFAULT_PAGE = 1
DEFAULT_PER_PAGE = 10
MAX_PER_PAGE = 100

def get_pagination_params():

    try:
        page = int(request.args.get("page", DEFAULT_PAGE))
    except ValueError:
        page = DEFAULT_PAGE

    try:
        per_page = int(request.args.get("per_page", DEFAULT_PER_PAGE))
    except ValueError:
        per_page = DEFAULT_PER_PAGE

    if page < 1:
        page = DEFAULT_PAGE

    if per_page < 1:
        per_page = DEFAULT_PER_PAGE

    if per_page > MAX_PER_PAGE:
        per_page = MAX_PER_PAGE

    return page, per_page

def build_pagination_meta(pagination):

    return {
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "pages": pagination.pages,
        "has_next": pagination.has_next,
        "has_prev": pagination.has_prev,
    }