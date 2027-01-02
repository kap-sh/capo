"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateBackendAPIRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.backend_api_resource_config


class CreateBackendAPIRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    backend_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the backend environment.</p>"""
    resource_config: NotRequired[
        "capo_amplifybackend.types.backend_api_resource_config.BackendAPIResourceConfig"
    ]
    """<p>The resource configuration for this request.</p>"""
    resource_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBackendAPIRequest) -> dict:
    out: dict = {}
    if "backend_environment_name" in value:
        out["backendEnvironmentName"] = value["backend_environment_name"]
    if "resource_config" in value:
        import capo_amplifybackend.types.backend_api_resource_config

        out["resourceConfig"] = (
            capo_amplifybackend.types.backend_api_resource_config._serialize_json(
                value["resource_config"]
            )
        )
    if "resource_name" in value:
        out["resourceName"] = value["resource_name"]
    return out
