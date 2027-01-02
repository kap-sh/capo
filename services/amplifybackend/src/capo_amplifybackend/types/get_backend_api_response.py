"""Generated from Smithy shape ``com.amazonaws.amplifybackend#GetBackendAPIResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.backend_api_resource_config


class GetBackendAPIResponse(TypedDict, closed=True):
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    backend_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the backend environment.</p>"""
    error: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>If the request fails, this error is returned.</p>"""
    resource_config: NotRequired[
        "capo_amplifybackend.types.backend_api_resource_config.BackendAPIResourceConfig"
    ]
    """<p>The resource configuration for this response object.</p>"""
    resource_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of this resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBackendAPIResponse:
    out: GetBackendAPIResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("backendEnvironmentName") is not None:
        out["backend_environment_name"] = data["backendEnvironmentName"]
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("resourceConfig") is not None:
        import capo_amplifybackend.types.backend_api_resource_config

        out["resource_config"] = (
            capo_amplifybackend.types.backend_api_resource_config._deserialize_json(
                data["resourceConfig"]
            )
        )
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    return out
