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
def _serialize_json(value: CreateAppRequest) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    if "source_config" in value:
        import capo_amplifygen3.types.app_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.app_source_config_request._serialize_json(
                value["source_config"]
            )
        )
    if "web" in value:
        import capo_amplifygen3.types.app_web_config_request

        out["Web"] = capo_amplifygen3.types.app_web_config_request._serialize_json(
            value["web"]
        )
    if "backend" in value:
        import capo_amplifygen3.types.app_backend_request

        out["Backend"] = capo_amplifygen3.types.app_backend_request._serialize_json(
            value["backend"]
        )
    import capo_amplifygen3.types.default_environments_configuration

    out["DefaultEnvironmentsConfiguration"] = (
        capo_amplifygen3.types.default_environments_configuration._serialize_json(
            value["default_environments_configuration"]
        )
    )
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map._serialize_json(value["tags"])
    return out
