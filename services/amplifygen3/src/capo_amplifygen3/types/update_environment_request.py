"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_role_arn
    import capo_amplifygen3.types.environment_role_permission_mode
    import capo_amplifygen3.types.environment_update_backend_request
    import capo_amplifygen3.types.environment_update_network_config_request
    import capo_amplifygen3.types.environment_update_source_config_request
    import capo_amplifygen3.types.environment_update_web_config_request
    import capo_amplifygen3.types.gradual_rollout_config
    import capo_amplifygen3.types.waf_log_config_request_list


class UpdateEnvironmentRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_role_arn: NotRequired[
        "capo_amplifygen3.types.environment_role_arn.EnvironmentRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role for the environment.</p>"""
    environment_role_permission_mode: NotRequired[
        "capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode"
    ]
    """<p>The permission mode for the environment's IAM role.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.environment_update_source_config_request.EnvironmentUpdateSourceConfigRequest"
    ]
    """<p>The source configuration for the environment.</p>"""
    waf_log_configs: NotRequired[
        "capo_amplifygen3.types.waf_log_config_request_list.WafLogConfigRequestList"
    ]
    """<p>A list of the environment's AWS WAF log configurations.</p>"""
    gradual_rollout_config: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
    ]
    """<p>The gradual rollout settings.</p>"""
    web: NotRequired[
        "capo_amplifygen3.types.environment_update_web_config_request.EnvironmentUpdateWebConfigRequest"
    ]
    """<p>The web hosting settings for the environment.</p>"""
    backend: NotRequired[
        "capo_amplifygen3.types.environment_update_backend_request.EnvironmentUpdateBackendRequest"
    ]
    """<p>The backend settings for the environment. You can specify Auth and Database only when the app has a backend. An app without a backend can specify this only to turn off backend log delivery. If you omit a member, that setting is unchanged.</p>"""
    network_config: NotRequired[
        "capo_amplifygen3.types.environment_update_network_config_request.EnvironmentUpdateNetworkConfigRequest"
    ]
    """<p>The VPC network configuration for the environment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateEnvironmentRequest) -> dict:
    out: dict = {}
    if "environment_role_arn" in value:
        out["EnvironmentRoleArn"] = value["environment_role_arn"]
    if "environment_role_permission_mode" in value:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["EnvironmentRolePermissionMode"] = (
            capo_amplifygen3.types.environment_role_permission_mode.serialize_json(
                value["environment_role_permission_mode"]
            )
        )
    if "source_config" in value:
        import capo_amplifygen3.types.environment_update_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.environment_update_source_config_request.serialize_json(
                value["source_config"]
            )
        )
    if "waf_log_configs" in value:
        import capo_amplifygen3.types.waf_log_config_request_list

        out["WafLogConfigs"] = (
            capo_amplifygen3.types.waf_log_config_request_list.serialize_json(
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
        import capo_amplifygen3.types.environment_update_web_config_request

        out["Web"] = (
            capo_amplifygen3.types.environment_update_web_config_request.serialize_json(
                value["web"]
            )
        )
    if "backend" in value:
        import capo_amplifygen3.types.environment_update_backend_request

        out["Backend"] = (
            capo_amplifygen3.types.environment_update_backend_request.serialize_json(
                value["backend"]
            )
        )
    if "network_config" in value:
        import capo_amplifygen3.types.environment_update_network_config_request

        out["NetworkConfig"] = (
            capo_amplifygen3.types.environment_update_network_config_request.serialize_json(
                value["network_config"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateEnvironmentRequest:
    out: UpdateEnvironmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    else:
        out["environment_name"] = ""
    if data.get("EnvironmentRoleArn") is not None:
        out["environment_role_arn"] = data["EnvironmentRoleArn"]
    if data.get("EnvironmentRolePermissionMode") is not None:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["environment_role_permission_mode"] = (
            capo_amplifygen3.types.environment_role_permission_mode.deserialize_json(
                data["EnvironmentRolePermissionMode"]
            )
        )
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.environment_update_source_config_request

        out["source_config"] = (
            capo_amplifygen3.types.environment_update_source_config_request.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("WafLogConfigs") is not None:
        import capo_amplifygen3.types.waf_log_config_request_list

        out["waf_log_configs"] = (
            capo_amplifygen3.types.waf_log_config_request_list.deserialize_json(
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
        import capo_amplifygen3.types.environment_update_web_config_request

        out["web"] = (
            capo_amplifygen3.types.environment_update_web_config_request.deserialize_json(
                data["Web"]
            )
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.environment_update_backend_request

        out["backend"] = (
            capo_amplifygen3.types.environment_update_backend_request.deserialize_json(
                data["Backend"]
            )
        )
    if data.get("NetworkConfig") is not None:
        import capo_amplifygen3.types.environment_update_network_config_request

        out["network_config"] = (
            capo_amplifygen3.types.environment_update_network_config_request.deserialize_json(
                data["NetworkConfig"]
            )
        )
    return out
