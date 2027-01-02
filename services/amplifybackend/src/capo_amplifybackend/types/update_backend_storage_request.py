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
def _serialize_json(value: UpdateBackendStorageRequest) -> dict:
    out: dict = {}
    if "resource_config" in value:
        import capo_amplifybackend.types.update_backend_storage_resource_config

        out["resourceConfig"] = (
            capo_amplifybackend.types.update_backend_storage_resource_config._serialize_json(
                value["resource_config"]
            )
        )
    if "resource_name" in value:
        out["resourceName"] = value["resource_name"]
    return out
