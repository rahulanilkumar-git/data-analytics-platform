from datetime import datetime

from app import db


class Dataset(db.Model):
    __tablename__ = "datasets"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    source = db.Column(db.String(80), nullable=False, default="upload")
    rows_count = db.Column(db.Integer, nullable=False, default=0)
    columns_count = db.Column(db.Integer, nullable=False, default=0)
    status = db.Column(db.String(50), nullable=False, default="pending")
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    processing_records = db.relationship(
        "ProcessingRecord", backref="dataset", lazy=True, cascade="all, delete-orphan"
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "filename": self.filename,
            "source": self.source,
            "rows_count": self.rows_count,
            "columns_count": self.columns_count,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
        }
