"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateBackendStorageResourceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.backend_storage_permissions
    import capo_amplifybackend.types.service_name


class CreateBackendStorageResourceConfig(TypedDict, closed=True):
    bucket_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the S3 bucket.</p>"""
    permissions: NotRequired[
        "capo_amplifybackend.types.backend_storage_permissions.BackendStoragePermissions"
    ]
    """<p>The authorization configuration for the storage S3 bucket.</p>"""
    service_name: NotRequired["capo_amplifybackend.types.service_name.ServiceName"]
    """<p>The name of the storage service.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBackendStorageResourceConfig) -> dict:
    out: dict = {}
    if "bucket_name" in value:
        out["bucketName"] = value["bucket_name"]
    if "permissions" in value:
        import capo_amplifybackend.types.backend_storage_permissions

        out["permissions"] = (
            capo_amplifybackend.types.backend_storage_permissions._serialize_json(
                value["permissions"]
            )
        )
    if "service_name" in value:
        import capo_amplifybackend.types.service_name

        out["serviceName"] = capo_amplifybackend.types.service_name._serialize_json(
            value["service_name"]
        )
    return out
