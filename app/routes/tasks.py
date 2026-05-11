from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import TaskHierarchy


tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.get("")
def list_tasks():
    entries = TaskHierarchy.query.order_by(
        TaskHierarchy.duty, TaskHierarchy.task, TaskHierarchy.subtask
    ).all()
    return jsonify({"tasks": [entry.to_dict() for entry in entries]})


@tasks_bp.post("")
def create_task():
    payload = request.get_json(silent=True) or {}
    required = ["duty", "task", "subtask"]
    missing = [field for field in required if not payload.get(field)]
    if missing:
        return jsonify({"error": "Missing required fields", "fields": missing}), 400

    entry = TaskHierarchy(
        duty=payload["duty"].strip(),
        task=payload["task"].strip(),
        subtask=payload["subtask"].strip(),
        owner=(payload.get("owner") or "").strip() or None,
        status=payload.get("status", "active"),
    )
    db.session.add(entry)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "This duty/task/subtask already exists"}), 409

    return jsonify({"task": entry.to_dict()}), 201


@tasks_bp.get("/validate")
def validate_hierarchy():
    entries = TaskHierarchy.query.all()
    invalid = [
        entry.to_dict()
        for entry in entries
        if not entry.duty.strip() or not entry.task.strip() or not entry.subtask.strip()
    ]
    return jsonify({"valid": len(invalid) == 0, "invalid_entries": invalid})
