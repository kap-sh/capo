"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_backend_request
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.app_source_config_request
    import capo_amplifygen3.types.app_web_config_request
    import capo_amplifygen3.types.default_environments_configuration
    import capo_amplifygen3.types.tag_map


class CreateAppRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest"
    ]
    """<p>The source repository configuration for the app.</p>"""
    web: NotRequired[
        "capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest"
    ]
    """<p>The web hosting settings for the app.</p>"""
    backend: NotRequired["capo_amplifygen3.types.app_backend_request.AppBackendRequest"]
    """<p>The backend settings for the app. Omit this for a frontend-only app.</p>"""
    default_environments_configuration: "capo_amplifygen3.types.default_environments_configuration.DefaultEnvironmentsConfiguration"
    """<p>The settings for the Production and Preview environments that Amplify creates for the app. Specify one entry for each environment.</p>"""
    tags: NotRequired["capo_amplifygen3.types.tag_map.TagMap"]
    """<p>The tags to apply to the resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAppRequest) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    if "source_config" in value:
        import capo_amplifygen3.types.app_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.app_source_config_request.serialize_json(
                value["source_config"]
            )
        )
    if "web" in value:
        import capo_amplifygen3.types.app_web_config_request

        out["Web"] = capo_amplifygen3.types.app_web_config_request.serialize_json(
            value["web"]
        )
    if "backend" in value:
        import capo_amplifygen3.types.app_backend_request

        out["Backend"] = capo_amplifygen3.types.app_backend_request.serialize_json(
            value["backend"]
        )
    import capo_amplifygen3.types.default_environments_configuration

    out["DefaultEnvironmentsConfiguration"] = (
        capo_amplifygen3.types.default_environments_configuration.serialize_json(
            value["default_environments_configuration"]
        )
    )
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateAppRequest:
    out: CreateAppRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.app_source_config_request

        out["source_config"] = (
            capo_amplifygen3.types.app_source_config_request.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("Web") is not None:
        import capo_amplifygen3.types.app_web_config_request

        out["web"] = capo_amplifygen3.types.app_web_config_request.deserialize_json(
            data["Web"]
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.app_backend_request

        out["backend"] = capo_amplifygen3.types.app_backend_request.deserialize_json(
            data["Backend"]
        )
    if data.get("DefaultEnvironmentsConfiguration") is not None:
        import capo_amplifygen3.types.default_environments_configuration

        out["default_environments_configuration"] = (
            capo_amplifygen3.types.default_environments_configuration.deserialize_json(
                data["DefaultEnvironmentsConfiguration"]
            )
        )
    else:
        out["default_environments_configuration"] = []
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map.deserialize_json(data["Tags"])
    return out
