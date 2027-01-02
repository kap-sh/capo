"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.environment_backend_summary
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_source_config
    import capo_amplifygen3.types.environment_type
    import capo_amplifygen3.types.environment_web_config_summary
    import capo_amplifygen3.types.waf_log_config_list


class EnvironmentSummary(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""
    type: "capo_amplifygen3.types.environment_type.EnvironmentType"
    """<p>The type of the environment.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.environment_source_config.EnvironmentSourceConfig"
    ]
    """<p>The source configuration for the environment.</p>"""
    waf_log_configs: NotRequired[
        "capo_amplifygen3.types.waf_log_config_list.WafLogConfigList"
    ]
    """<p>A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration.</p>"""
    web: NotRequired[
        "capo_amplifygen3.types.environment_web_config_summary.EnvironmentWebConfigSummary"
    ]
    """<p>The web hosting settings for the environment.</p>"""
    backend: NotRequired[
        "capo_amplifygen3.types.environment_backend_summary.EnvironmentBackendSummary"
    ]
    """<p>The backend log settings for the environment. Present only when the app has a backend.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the environment was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the environment was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentSummary:
    out: EnvironmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("EnvironmentArn") is not None:
        out["environment_arn"] = data["EnvironmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("Type") is not None:
        import capo_amplifygen3.types.environment_type

        out["type"] = capo_amplifygen3.types.environment_type._deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_amplifygen3.types.environment_type.EnvironmentType", ""
        )
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.environment_source_config

        out["source_config"] = (
            capo_amplifygen3.types.environment_source_config._deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("WafLogConfigs") is not None:
        import capo_amplifygen3.types.waf_log_config_list

        out["waf_log_configs"] = (
            capo_amplifygen3.types.waf_log_config_list._deserialize_json(
                data["WafLogConfigs"]
            )
        )
    if data.get("Web") is not None:
        import capo_amplifygen3.types.environment_web_config_summary

        out["web"] = (
            capo_amplifygen3.types.environment_web_config_summary._deserialize_json(
                data["Web"]
            )
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.environment_backend_summary

        out["backend"] = (
            capo_amplifygen3.types.environment_backend_summary._deserialize_json(
                data["Backend"]
            )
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
