from pathlib import Path
from uuid import uuid4

from flask import Blueprint, current_app, jsonify
from werkzeug.utils import secure_filename

from app import db
from app.models import Dataset
from app.services.azure_storage import download_blob, list_blobs, summarize_blobs
from app.services.data_processor import is_allowed_file, load_dataframe, profile_dataframe


azure_bp = Blueprint("azure", __name__)


@azure_bp.get("/blobs")
def blobs():
    try:
        blob_items = list_blobs(
            current_app.config["AZURE_STORAGE_CONNECTION_STRING"],
            current_app.config["AZURE_STORAGE_CONTAINER"],
        )
    except (RuntimeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"blobs": blob_items})


@azure_bp.get("/stats")
def blob_stats():
    try:
        blob_items = list_blobs(
            current_app.config["AZURE_STORAGE_CONNECTION_STRING"],
            current_app.config["AZURE_STORAGE_CONTAINER"],
        )
    except (RuntimeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"stats": summarize_blobs(blob_items)})


@azure_bp.post("/process/<path:blob_name>")
def process_blob(blob_name):
    if not is_allowed_file(blob_name):
        return jsonify({"error": "Only .csv, .xlsx, and .xls blobs can be processed"}), 400

    upload_dir = Path(current_app.config["UPLOAD_FOLDER"])
    upload_dir.mkdir(parents=True, exist_ok=True)
    stored_name = f"{uuid4().hex}_{secure_filename(Path(blob_name).name)}"
    destination = upload_dir / stored_name

    try:
        download_blob(
            current_app.config["AZURE_STORAGE_CONNECTION_STRING"],
            current_app.config["AZURE_STORAGE_CONTAINER"],
            blob_name,
            destination,
        )
        df = load_dataframe(destination)
    except (RuntimeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

    dataset = Dataset(
        name=Path(blob_name).stem,
        filename=stored_name,
        source="azure_blob",
        rows_count=int(df.shape[0]),
        columns_count=int(df.shape[1]),
        status="processed",
    )
    db.session.add(dataset)
    db.session.commit()

    return jsonify({"dataset": dataset.to_dict(), "profile": profile_dataframe(df)}), 201
