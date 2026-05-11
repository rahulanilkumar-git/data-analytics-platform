from datetime import datetime

from app import db


class ProcessingRecord(db.Model):
    __tablename__ = "processing_records"

    id = db.Column(db.Integer, primary_key=True)
    dataset_id = db.Column(db.Integer, db.ForeignKey("datasets.id"), nullable=False)
    operation = db.Column(db.String(120), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="queued")
    message = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "dataset_id": self.dataset_id,
            "operation": self.operation,
            "status": self.status,
            "message": self.message,
            "created_at": self.created_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
        }
