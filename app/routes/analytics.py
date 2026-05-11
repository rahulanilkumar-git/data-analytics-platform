from collections import defaultdict
from pathlib import Path

from flask import Blueprint, current_app, jsonify
from sqlalchemy import func

from app import db
from app.models import Dataset, TaskHierarchy
from app.services.data_processor import load_dataframe


analytics_bp = Blueprint("analytics", __name__)


def _sum_column(column_name):
    total = 0
    matched_datasets = 0
    for dataset in Dataset.query.filter_by(status="processed").all():
        path = Path(current_app.config["UPLOAD_FOLDER"]) / dataset.filename
        if not path.exists():
            continue
        df = load_dataframe(path)
        if column_name in df.columns:
            total += float(df[column_name].fillna(0).sum())
            matched_datasets += 1
    return total, matched_datasets


def _patient_summary():
    patient_ids = set()
    active = set()
    matched_datasets = 0

    for dataset in Dataset.query.filter_by(status="processed").all():
        path = Path(current_app.config["UPLOAD_FOLDER"]) / dataset.filename
        if not path.exists():
            continue
        df = load_dataframe(path)
        if "patient_id" not in df.columns:
            continue

        matched_datasets += 1
        ids = df["patient_id"].dropna().astype(str)
        patient_ids.update(ids)
        if "patient_status" in df.columns:
            active_ids = df[
                df["patient_status"].astype(str).str.lower().isin(["active", "open"])
            ]["patient_id"].dropna().astype(str)
            active.update(active_ids)

    return {
        "total": len(patient_ids),
        "active": len(active),
        "datasets_used": matched_datasets,
    }


@analytics_bp.get("/dashboard")
def dashboard_metrics():
    totals = db.session.query(
        func.count(Dataset.id),
        func.coalesce(func.sum(Dataset.rows_count), 0),
        func.coalesce(func.sum(Dataset.columns_count), 0),
    ).one()

    by_status = (
        db.session.query(Dataset.status, func.count(Dataset.id))
        .group_by(Dataset.status)
        .all()
    )

    return jsonify(
        {
            "datasets": int(totals[0]),
            "rows_processed": int(totals[1]),
            "columns_processed": int(totals[2]),
            "datasets_by_status": {status: count for status, count in by_status},
        }
    )


@analytics_bp.get("/hierarchy")
def hierarchy_metrics():
    entries = TaskHierarchy.query.order_by(
        TaskHierarchy.duty, TaskHierarchy.task, TaskHierarchy.subtask
    ).all()
    hierarchy = defaultdict(lambda: defaultdict(list))

    for entry in entries:
        hierarchy[entry.duty][entry.task].append(entry.subtask)

    return jsonify(
        {
            "hierarchy": {
                duty: dict(tasks) for duty, tasks in sorted(hierarchy.items())
            },
            "total_subtasks": len(entries),
        }
    )


@analytics_bp.get("/revenue")
def revenue_metrics():
    total, matched_datasets = _sum_column("revenue")
    return jsonify(
        {
            "revenue": {
                "total": round(total, 2),
                "currency": "CAD",
                "datasets_used": matched_datasets,
            }
        }
    )


@analytics_bp.get("/performance")
def performance_metrics():
    videos_processed, video_datasets = _sum_column("videos_processed")
    processing_minutes, time_datasets = _sum_column("processing_minutes")
    return jsonify(
        {
            "performance": {
                "videos_processed": int(videos_processed),
                "processing_minutes": round(processing_minutes, 2),
                "datasets_used": max(video_datasets, time_datasets),
            }
        }
    )


@analytics_bp.get("/patients")
def patient_metrics():
    return jsonify({"patients": _patient_summary()})
