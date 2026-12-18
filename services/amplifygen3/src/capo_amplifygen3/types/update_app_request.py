"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_backend_request
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.app_update_source_config_request
    import capo_amplifygen3.types.app_update_web_config_request


class UpdateAppRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest"
    ]
    """<p>The source configuration for the app.</p>"""
    web: NotRequired[
        "capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest"
    ]
    """<p>The web hosting settings for the app.</p>"""
    backend: NotRequired["capo_amplifygen3.types.app_backend_request.AppBackendRequest"]
    """<p>The backend settings for the app. Specify this to add a backend to an app that doesn't have one. For an app that already has a backend, you can change only the migrations directory. Omit this to leave the backend unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAppRequest) -> dict:
    out: dict = {}
    if "source_config" in value:
        import capo_amplifygen3.types.app_update_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.app_update_source_config_request.serialize_json(
                value["source_config"]
            )
        )
    if "web" in value:
        import capo_amplifygen3.types.app_update_web_config_request

        out["Web"] = (
            capo_amplifygen3.types.app_update_web_config_request.serialize_json(
                value["web"]
            )
        )
    if "backend" in value:
        import capo_amplifygen3.types.app_backend_request

        out["Backend"] = capo_amplifygen3.types.app_backend_request.serialize_json(
            value["backend"]
        )
    return out


def deserialize_json(data: dict) -> UpdateAppRequest:
    out: UpdateAppRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.app_update_source_config_request

        out["source_config"] = (
            capo_amplifygen3.types.app_update_source_config_request.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("Web") is not None:
        import capo_amplifygen3.types.app_update_web_config_request

        out["web"] = (
            capo_amplifygen3.types.app_update_web_config_request.deserialize_json(
                data["Web"]
            )
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.app_backend_request

        out["backend"] = capo_amplifygen3.types.app_backend_request.deserialize_json(
            data["Backend"]
        )
    return out
