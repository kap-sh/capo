"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_arn
    import capo_amplifygen3.types.app_backend
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.app_source_config
    import capo_amplifygen3.types.app_web_config
    import capo_amplifygen3.types.waf_config_list


class GetAppResponse(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    app_arn: "capo_amplifygen3.types.app_arn.AppArn"
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.app_source_config.AppSourceConfig"
    ]
    """<p>The source configuration for the app.</p>"""
    web: NotRequired["capo_amplifygen3.types.app_web_config.AppWebConfig"]
    """<p>The web hosting settings for the app.</p>"""
    backend: NotRequired["capo_amplifygen3.types.app_backend.AppBackend"]
    """<p>The backend settings for the app. Present only when the app has a backend.</p>"""
    waf_configs: NotRequired["capo_amplifygen3.types.waf_config_list.WafConfigList"]
    """<p>A list of the app's AWS WAF configurations. Omitted when the app has no web ACL association.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the app was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the app was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAppResponse:
    out: GetAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("AppArn") is not None:
        out["app_arn"] = data["AppArn"]
    else:
        out["app_arn"] = ""
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.app_source_config

        out["source_config"] = (
            capo_amplifygen3.types.app_source_config._deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("Web") is not None:
        import capo_amplifygen3.types.app_web_config

        out["web"] = capo_amplifygen3.types.app_web_config._deserialize_json(
            data["Web"]
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.app_backend

        out["backend"] = capo_amplifygen3.types.app_backend._deserialize_json(
            data["Backend"]
        )
    if data.get("WafConfigs") is not None:
        import capo_amplifygen3.types.waf_config_list

        out["waf_configs"] = capo_amplifygen3.types.waf_config_list._deserialize_json(
            data["WafConfigs"]
        )
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
