"""Generated from Smithy shape ``com.amazonaws.amplifybackend#GetBackendStorageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.get_backend_storage_resource_config


class GetBackendStorageResponse(TypedDict, closed=True):
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    backend_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the backend environment.</p>"""
    resource_config: NotRequired[
        "capo_amplifybackend.types.get_backend_storage_resource_config.GetBackendStorageResourceConfig"
    ]
    """<p>The resource configuration for the backend storage resource.</p>"""
    resource_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the storage resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBackendStorageResponse:
    out: GetBackendStorageResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("backendEnvironmentName") is not None:
        out["backend_environment_name"] = data["backendEnvironmentName"]
    if data.get("resourceConfig") is not None:
        import capo_amplifybackend.types.get_backend_storage_resource_config

        out["resource_config"] = (
            capo_amplifybackend.types.get_backend_storage_resource_config._deserialize_json(
                data["resourceConfig"]
            )
        )
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    return out
