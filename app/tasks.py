"""In-memory task store and REST endpoints (SQLite/PostgreSQL come in later TPs)."""

from itertools import count

from flask import Blueprint, abort, jsonify, request

from app.services import ValidationError, validate_title


bp = Blueprint("tasks", __name__, url_prefix="/tasks")

_tasks: dict[int, dict] = {}
_ids = count(1)


def reset_store() -> None:
    """Empty the store and restart ids (used by the test suite)."""
    global _ids
    _tasks.clear()
    _ids = count(1)


@bp.get("")
def list_tasks():
    done = request.args.get("done")

    if done is None:
        return jsonify(list(_tasks.values()))

    if done.lower() not in {"true", "false"}:
        abort(400, description="done must be true or false")

    status = done.lower() == "true"
    filtered_tasks = [task for task in _tasks.values() if task["done"] == status]

    return jsonify(filtered_tasks)

@bp.get("/<int:task_id>")
def get_task(task_id: int):
    task = _tasks.get(task_id)

    if task is None:
        abort(404, description=f"task {task_id} not found")

    return jsonify(task)
@bp.post("")
def create_task():
    payload = request.get_json(silent=True) or {}

    try:
        title = validate_title(payload.get("title"))
    except ValidationError as exc:
        abort(400, description=str(exc))

    task = {"id": next(_ids), "title": title, "done": False}
    _tasks[task["id"]] = task
    return jsonify(task), 201


@bp.patch("/<int:task_id>/complete")
def complete_task(task_id: int):
    task = _tasks.get(task_id) or abort(404)
    task["done"] = True
    return jsonify(task)


@bp.delete("/<int:task_id>")
def delete_task(task_id: int):
    task = _tasks.pop(task_id, None)
    if task is None:
        abort(404)
    return "", 204
