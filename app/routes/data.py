from pathlib import Path
from uuid import uuid4

from flask import Blueprint, current_app, jsonify, request
from werkzeug.utils import secure_filename

from app import db
from app.models import Dataset
from app.services.data_processor import (
    filter_dataframe,
    is_allowed_file,
    load_dataframe,
    profile_dataframe,
)


data_bp = Blueprint("data", __name__)


@data_bp.post("/upload")
def upload_dataset():
    uploaded_file = request.files.get("file")
    if not uploaded_file or uploaded_file.filename == "":
        return jsonify({"error": "A CSV or Excel file is required"}), 400

    if not is_allowed_file(uploaded_file.filename):
        return jsonify({"error": "Only .csv, .xlsx, and .xls files are supported"}), 400

    upload_dir = Path(current_app.config["UPLOAD_FOLDER"])
    upload_dir.mkdir(parents=True, exist_ok=True)

    original_name = secure_filename(uploaded_file.filename)
    stored_name = f"{uuid4().hex}_{original_name}"
    file_path = upload_dir / stored_name
    uploaded_file.save(file_path)

    df = load_dataframe(file_path)
    dataset = Dataset(
        name=request.form.get("name", Path(original_name).stem),
        filename=stored_name,
        rows_count=int(df.shape[0]),
        columns_count=int(df.shape[1]),
        status="processed",
    )
    db.session.add(dataset)
    db.session.commit()

    return jsonify({"dataset": dataset.to_dict(), "profile": profile_dataframe(df)}), 201


@data_bp.get("/datasets")
def list_datasets():
    datasets = Dataset.query.order_by(Dataset.created_at.desc()).all()
    return jsonify({"datasets": [dataset.to_dict() for dataset in datasets]})


@data_bp.get("/datasets/<int:dataset_id>")
def get_dataset(dataset_id):
    dataset = Dataset.query.get_or_404(dataset_id)
    return jsonify({"dataset": dataset.to_dict()})


@data_bp.get("/datasets/<int:dataset_id>/query")
def query_dataset(dataset_id):
    dataset = Dataset.query.get_or_404(dataset_id)
    file_path = Path(current_app.config["UPLOAD_FOLDER"]) / dataset.filename

    df = load_dataframe(file_path)
    limit = min(int(request.args.get("limit", 100)), 1000)
    records = filter_dataframe(
        df,
        column=request.args.get("column"),
        value=request.args.get("value"),
        limit=limit,
    )

    return jsonify({"dataset": dataset.to_dict(), "records": records})
