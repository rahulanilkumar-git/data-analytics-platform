from flask import Blueprint, current_app, jsonify

from app.services.powerbi import is_powerbi_configured, refresh_powerbi_dataset


powerbi_bp = Blueprint("powerbi", __name__)


@powerbi_bp.get("/status")
def powerbi_status():
    workspace_id = current_app.config["POWER_BI_WORKSPACE_ID"]
    dataset_id = current_app.config["POWER_BI_DATASET_ID"]

    return jsonify(
        {
            "configured": is_powerbi_configured(current_app.config),
            "workspace_id": workspace_id or None,
            "dataset_id": dataset_id or None,
            "auth_configured": bool(
                current_app.config["POWER_BI_TENANT_ID"]
                and current_app.config["POWER_BI_CLIENT_ID"]
                and current_app.config["POWER_BI_CLIENT_SECRET"]
            ),
        }
    )


@powerbi_bp.post("/refresh")
def refresh_dataset():
    workspace_id = current_app.config["POWER_BI_WORKSPACE_ID"]
    dataset_id = current_app.config["POWER_BI_DATASET_ID"]

    if not is_powerbi_configured(current_app.config):
        return (
            jsonify(
                {
                    "error": "Power BI credentials are not fully configured",
                    "status": "not_configured",
                }
            ),
            400,
        )

    try:
        result = refresh_powerbi_dataset(current_app.config)
    except Exception as exc:
        return jsonify({"error": str(exc), "status": "failed"}), 502

    return jsonify(
        {"workspace_id": workspace_id, "dataset_id": dataset_id, **result}
    )
