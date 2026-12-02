"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.environment_backend
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_network_config
    import capo_amplifygen3.types.environment_role_arn
    import capo_amplifygen3.types.environment_role_permission_mode
    import capo_amplifygen3.types.environment_source_config
    import capo_amplifygen3.types.environment_type
    import capo_amplifygen3.types.environment_web_config
    import capo_amplifygen3.types.gradual_rollout_config
    import capo_amplifygen3.types.waf_log_config_list


class GetEnvironmentResponse(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of the environment.</p>"""
    type: "capo_amplifygen3.types.environment_type.EnvironmentType"
    """<p>The type of the environment.</p>"""
    environment_role_arn: (
        "capo_amplifygen3.types.environment_role_arn.EnvironmentRoleArn"
    )
    """<p>The Amazon Resource Name (ARN) of the IAM role for the environment.</p>"""
    environment_role_permission_mode: NotRequired[
        "capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode"
    ]
    """<p>The permission mode for the environment's IAM role.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.environment_source_config.EnvironmentSourceConfig"
    ]
    """<p>The source configuration for the environment.</p>"""
    waf_log_configs: NotRequired[
        "capo_amplifygen3.types.waf_log_config_list.WafLogConfigList"
    ]
    """<p>A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration.</p>"""
    gradual_rollout_config: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
    ]
    """<p>The gradual rollout settings.</p>"""
    web: NotRequired[
        "capo_amplifygen3.types.environment_web_config.EnvironmentWebConfig"
    ]
    """<p>The web hosting settings for the environment.</p>"""
    backend: NotRequired[
        "capo_amplifygen3.types.environment_backend.EnvironmentBackend"
    ]
    """<p>The backend settings for the environment. Database is present only when the app has a backend. Auth is present whenever it is stored.</p>"""
    network_config: NotRequired[
        "capo_amplifygen3.types.environment_network_config.EnvironmentNetworkConfig"
    ]
    """<p>The VPC network configuration for the environment.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the environment was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the environment was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetEnvironmentResponse) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["EnvironmentName"] = value["environment_name"]
    out["EnvironmentArn"] = value["environment_arn"]
    import capo_amplifygen3.types.environment_type

    out["Type"] = capo_amplifygen3.types.environment_type.serialize_json(value["type"])
    out["EnvironmentRoleArn"] = value["environment_role_arn"]
    if "environment_role_permission_mode" in value:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["EnvironmentRolePermissionMode"] = (
            capo_amplifygen3.types.environment_role_permission_mode.serialize_json(
                value["environment_role_permission_mode"]
            )
        )
    if "source_config" in value:
        import capo_amplifygen3.types.environment_source_config

        out["SourceConfig"] = (
            capo_amplifygen3.types.environment_source_config.serialize_json(
                value["source_config"]
            )
        )
    if "waf_log_configs" in value:
        import capo_amplifygen3.types.waf_log_config_list

        out["WafLogConfigs"] = (
            capo_amplifygen3.types.waf_log_config_list.serialize_json(
                value["waf_log_configs"]
            )
        )
    if "gradual_rollout_config" in value:
        import capo_amplifygen3.types.gradual_rollout_config

        out["GradualRolloutConfig"] = (
            capo_amplifygen3.types.gradual_rollout_config.serialize_json(
                value["gradual_rollout_config"]
            )
        )
    if "web" in value:
        import capo_amplifygen3.types.environment_web_config

        out["Web"] = capo_amplifygen3.types.environment_web_config.serialize_json(
            value["web"]
        )
    if "backend" in value:
        import capo_amplifygen3.types.environment_backend

        out["Backend"] = capo_amplifygen3.types.environment_backend.serialize_json(
            value["backend"]
        )
    if "network_config" in value:
        import capo_amplifygen3.types.environment_network_config

        out["NetworkConfig"] = (
            capo_amplifygen3.types.environment_network_config.serialize_json(
                value["network_config"]
            )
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


def deserialize_json(data: dict) -> GetEnvironmentResponse:
    out: GetEnvironmentResponse = {}  # type: ignore[typeddict-item]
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

        out["type"] = capo_amplifygen3.types.environment_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_amplifygen3.types.environment_type.EnvironmentType", ""
        )
    if data.get("EnvironmentRoleArn") is not None:
        out["environment_role_arn"] = data["EnvironmentRoleArn"]
    else:
        out["environment_role_arn"] = ""
    if data.get("EnvironmentRolePermissionMode") is not None:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["environment_role_permission_mode"] = (
            capo_amplifygen3.types.environment_role_permission_mode.deserialize_json(
                data["EnvironmentRolePermissionMode"]
            )
        )
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.environment_source_config

        out["source_config"] = (
            capo_amplifygen3.types.environment_source_config.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("WafLogConfigs") is not None:
        import capo_amplifygen3.types.waf_log_config_list

        out["waf_log_configs"] = (
            capo_amplifygen3.types.waf_log_config_list.deserialize_json(
                data["WafLogConfigs"]
            )
        )
    if data.get("GradualRolloutConfig") is not None:
        import capo_amplifygen3.types.gradual_rollout_config

        out["gradual_rollout_config"] = (
            capo_amplifygen3.types.gradual_rollout_config.deserialize_json(
                data["GradualRolloutConfig"]
            )
        )
    if data.get("Web") is not None:
        import capo_amplifygen3.types.environment_web_config

        out["web"] = capo_amplifygen3.types.environment_web_config.deserialize_json(
            data["Web"]
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.environment_backend

        out["backend"] = capo_amplifygen3.types.environment_backend.deserialize_json(
            data["Backend"]
        )
    if data.get("NetworkConfig") is not None:
        import capo_amplifygen3.types.environment_network_config

        out["network_config"] = (
            capo_amplifygen3.types.environment_network_config.deserialize_json(
                data["NetworkConfig"]
            )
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
