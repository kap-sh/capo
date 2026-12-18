"""Generated from Smithy shape ``com.amazonaws.amplifybackend#UpdateBackendStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.update_backend_storage_resource_config


class UpdateBackendStorageRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_environment_name: "capo_amplifybackend.types.__string.__string"
    """<p>The name of the backend environment.</p>"""
    resource_config: NotRequired[
        "capo_amplifybackend.types.update_backend_storage_resource_config.UpdateBackendStorageResourceConfig"
    ]
    """<p>The resource configuration for updating backend storage.</p>"""
    resource_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the storage resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateBackendStorageRequest) -> dict:
    out: dict = {}
    if "resource_config" in value:
        import capo_amplifybackend.types.update_backend_storage_resource_config

        out["resourceConfig"] = (
            capo_amplifybackend.types.update_backend_storage_resource_config.serialize_json(
                value["resource_config"]
            )
        )
    if "resource_name" in value:
        out["resourceName"] = value["resource_name"]
    return out


def deserialize_json(data: dict) -> UpdateBackendStorageRequest:
    out: UpdateBackendStorageRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    else:
        out["app_id"] = ""
    if data.get("BackendEnvironmentName") is not None:
        out["backend_environment_name"] = data["BackendEnvironmentName"]
    else:
        out["backend_environment_name"] = ""
    if data.get("resourceConfig") is not None:
        import capo_amplifybackend.types.update_backend_storage_resource_config

        out["resource_config"] = (
            capo_amplifybackend.types.update_backend_storage_resource_config.deserialize_json(
                data["resourceConfig"]
            )
        )
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    return out
