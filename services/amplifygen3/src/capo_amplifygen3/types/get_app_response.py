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
def serialize_json(value: GetAppResponse) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["AppArn"] = value["app_arn"]
    if "source_config" in value:
        import capo_amplifygen3.types.app_source_config

        out["SourceConfig"] = capo_amplifygen3.types.app_source_config.serialize_json(
            value["source_config"]
        )
    if "web" in value:
        import capo_amplifygen3.types.app_web_config

        out["Web"] = capo_amplifygen3.types.app_web_config.serialize_json(value["web"])
    if "backend" in value:
        import capo_amplifygen3.types.app_backend

        out["Backend"] = capo_amplifygen3.types.app_backend.serialize_json(
            value["backend"]
        )
    if "waf_configs" in value:
        import capo_amplifygen3.types.waf_config_list

        out["WafConfigs"] = capo_amplifygen3.types.waf_config_list.serialize_json(
            value["waf_configs"]
        )
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetAppResponse:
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
            capo_amplifygen3.types.app_source_config.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("Web") is not None:
        import capo_amplifygen3.types.app_web_config

        out["web"] = capo_amplifygen3.types.app_web_config.deserialize_json(data["Web"])
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.app_backend

        out["backend"] = capo_amplifygen3.types.app_backend.deserialize_json(
            data["Backend"]
        )
    if data.get("WafConfigs") is not None:
        import capo_amplifygen3.types.waf_config_list

        out["waf_configs"] = capo_amplifygen3.types.waf_config_list.deserialize_json(
            data["WafConfigs"]
        )
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
