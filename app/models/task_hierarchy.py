from datetime import datetime

from app import db


class TaskHierarchy(db.Model):
    __tablename__ = "task_hierarchy"

    id = db.Column(db.Integer, primary_key=True)
    duty = db.Column(db.String(255), nullable=False)
    task = db.Column(db.String(255), nullable=False)
    subtask = db.Column(db.String(255), nullable=False)
    owner = db.Column(db.String(120), nullable=True)
    status = db.Column(db.String(50), nullable=False, default="active")
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint("duty", "task", "subtask", name="uq_duty_task_subtask"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "duty": self.duty,
            "task": self.task,
            "subtask": self.subtask,
            "owner": self.owner,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
        }
