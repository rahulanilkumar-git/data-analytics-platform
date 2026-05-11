from azure.core.exceptions import AzureError
from azure.storage.blob import BlobServiceClient


def get_blob_service(connection_string):
    if not connection_string:
        raise ValueError("Azure storage connection string is not configured")
    return BlobServiceClient.from_connection_string(connection_string)


def list_blobs(connection_string, container_name):
    service = get_blob_service(connection_string)
    container = service.get_container_client(container_name)
    try:
        return [
            {
                "name": blob.name,
                "size": blob.size,
                "last_modified": blob.last_modified.isoformat()
                if blob.last_modified
                else None,
            }
            for blob in container.list_blobs()
        ]
    except AzureError as exc:
        raise RuntimeError(f"Azure blob listing failed: {exc}") from exc


def summarize_blobs(blobs):
    total_size = sum(blob.get("size") or 0 for blob in blobs)
    return {
        "blob_count": len(blobs),
        "total_size_bytes": total_size,
        "total_size_mb": round(total_size / (1024 * 1024), 2),
    }


def download_blob(connection_string, container_name, blob_name, destination_path):
    service = get_blob_service(connection_string)
    blob_client = service.get_blob_client(container=container_name, blob=blob_name)
    try:
        with open(destination_path, "wb") as file:
            file.write(blob_client.download_blob().readall())
    except AzureError as exc:
        raise RuntimeError(f"Azure blob download failed: {exc}") from exc

    return destination_path
