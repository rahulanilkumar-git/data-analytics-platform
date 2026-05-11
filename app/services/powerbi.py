import requests
from msal import ConfidentialClientApplication


POWER_BI_SCOPE = ["https://analysis.windows.net/powerbi/api/.default"]


def is_powerbi_configured(config):
    required = [
        "POWER_BI_WORKSPACE_ID",
        "POWER_BI_DATASET_ID",
        "POWER_BI_TENANT_ID",
        "POWER_BI_CLIENT_ID",
        "POWER_BI_CLIENT_SECRET",
    ]
    return all(config.get(key) for key in required)


def refresh_powerbi_dataset(config):
    if not is_powerbi_configured(config):
        raise ValueError("Power BI tenant, client, workspace, and dataset settings are required")

    app = ConfidentialClientApplication(
        client_id=config["POWER_BI_CLIENT_ID"],
        client_credential=config["POWER_BI_CLIENT_SECRET"],
        authority=f"https://login.microsoftonline.com/{config['POWER_BI_TENANT_ID']}",
    )
    token = app.acquire_token_for_client(scopes=POWER_BI_SCOPE)
    access_token = token.get("access_token")
    if not access_token:
        raise RuntimeError(token.get("error_description", "Power BI authentication failed"))

    url = (
        "https://api.powerbi.com/v1.0/myorg/groups/"
        f"{config['POWER_BI_WORKSPACE_ID']}/datasets/{config['POWER_BI_DATASET_ID']}/refreshes"
    )
    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {access_token}"},
        json={"notifyOption": "NoNotification"},
        timeout=30,
    )
    response.raise_for_status()
    return {"status": "submitted", "status_code": response.status_code}
