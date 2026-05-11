from datetime import datetime

from flask import Blueprint, jsonify


health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health_check():
    return jsonify({"status": "ok", "service": "data-analytics-platform"})


@health_bp.get("/version")
def version():
    return jsonify(
        {
            "name": "data-analytics-platform",
            "version": "0.1.0",
            "timestamp": datetime.utcnow().isoformat(),
        }
    )
