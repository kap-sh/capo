"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateBackendRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.resource_config


class CreateBackendRequest(TypedDict, closed=True):
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    app_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the app.</p>"""
    backend_environment_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the backend environment.</p>"""
    resource_config: NotRequired[
        "capo_amplifybackend.types.resource_config.ResourceConfig"
    ]
    """<p>The resource configuration for creating a backend.</p>"""
    resource_name: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The name of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBackendRequest) -> dict:
    out: dict = {}
    if "app_id" in value:
        out["appId"] = value["app_id"]
    if "app_name" in value:
        out["appName"] = value["app_name"]
    if "backend_environment_name" in value:
        out["backendEnvironmentName"] = value["backend_environment_name"]
    if "resource_config" in value:
        import capo_amplifybackend.types.resource_config

        out["resourceConfig"] = (
            capo_amplifybackend.types.resource_config._serialize_json(
                value["resource_config"]
            )
        )
    if "resource_name" in value:
        out["resourceName"] = value["resource_name"]
    return out
