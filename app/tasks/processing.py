from datetime import datetime
from pathlib import Path

from app import create_app, db
from app.celery_app import celery
from app.models import Dataset, ProcessingRecord
from app.services.data_processor import load_dataframe


@celery.task(name="process_dataset")
def process_dataset(dataset_id):
    app = create_app()
    with app.app_context():
        dataset = Dataset.query.get(dataset_id)
        if not dataset:
            return {"status": "failed", "message": "Dataset not found"}

        record = ProcessingRecord(
            dataset_id=dataset.id, operation="profile_dataset", status="running"
        )
        db.session.add(record)
        db.session.commit()

        try:
            path = Path(app.config["UPLOAD_FOLDER"]) / dataset.filename
            df = load_dataframe(path)
            dataset.rows_count = int(df.shape[0])
            dataset.columns_count = int(df.shape[1])
            dataset.status = "processed"
            record.status = "completed"
            record.completed_at = datetime.utcnow()
            record.message = "Dataset profile completed"
            db.session.commit()
            return {"status": "completed", "dataset_id": dataset.id}
        except Exception as exc:
            dataset.status = "failed"
            record.status = "failed"
            record.message = str(exc)
            record.completed_at = datetime.utcnow()
            db.session.commit()
            return {"status": "failed", "message": str(exc)}
