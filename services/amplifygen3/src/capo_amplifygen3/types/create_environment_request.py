"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_backend_config_request
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_network_config_request
    import capo_amplifygen3.types.environment_role_arn
    import capo_amplifygen3.types.environment_role_permission_mode
    import capo_amplifygen3.types.environment_source_config_request
    import capo_amplifygen3.types.environment_web_config_request
    import capo_amplifygen3.types.gradual_rollout_config
    import capo_amplifygen3.types.tag_map


class CreateEnvironmentRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_role_arn: (
        "capo_amplifygen3.types.environment_role_arn.EnvironmentRoleArn"
    )
    """<p>The Amazon Resource Name (ARN) of the IAM role for the environment.</p>"""
    environment_role_permission_mode: NotRequired[
        "capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode"
    ]
    """<p>The permission mode for the environment's IAM role.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.environment_source_config_request.EnvironmentSourceConfigRequest"
    ]
    """<p>The source configuration for the environment.</p>"""
    gradual_rollout_config: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
    ]
    """<p>The gradual rollout settings for the environment.</p>"""
    tags: NotRequired["capo_amplifygen3.types.tag_map.TagMap"]
    """<p>The tags to apply to the resource.</p>"""
    web: NotRequired[
        "capo_amplifygen3.types.environment_web_config_request.EnvironmentWebConfigRequest"
    ]
    """<p>The web hosting settings for the environment.</p>"""
    network_config: NotRequired[
        "capo_amplifygen3.types.environment_network_config_request.EnvironmentNetworkConfigRequest"
    ]
    """<p>The VPC network configuration for the environment.</p>"""
    backend: NotRequired[
        "capo_amplifygen3.types.environment_backend_config_request.EnvironmentBackendConfigRequest"
    ]
    """<p>The backend settings for the environment. You can specify this only when the app has a backend. If you omit this, the default authentication settings and the plan's default database settings are used.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateEnvironmentRequest) -> dict:
    out: dict = {}
    out["EnvironmentName"] = value["environment_name"]
    out["EnvironmentRoleArn"] = value["environment_role_arn"]
    if "environment_role_permission_mode" in value:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["EnvironmentRolePermissionMode"] = (
            capo_amplifygen3.types.environment_role_permission_mode.serialize_json(
                value["environment_role_permission_mode"]
            )
        )
    if "source_config" in value:
        import capo_amplifygen3.types.environment_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.environment_source_config_request.serialize_json(
                value["source_config"]
            )
        )
    if "gradual_rollout_config" in value:
        import capo_amplifygen3.types.gradual_rollout_config

        out["GradualRolloutConfig"] = (
            capo_amplifygen3.types.gradual_rollout_config.serialize_json(
                value["gradual_rollout_config"]
            )
        )
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map.serialize_json(value["tags"])
    if "web" in value:
        import capo_amplifygen3.types.environment_web_config_request

        out["Web"] = (
            capo_amplifygen3.types.environment_web_config_request.serialize_json(
                value["web"]
            )
        )
    if "network_config" in value:
        import capo_amplifygen3.types.environment_network_config_request

        out["NetworkConfig"] = (
            capo_amplifygen3.types.environment_network_config_request.serialize_json(
                value["network_config"]
            )
        )
    if "backend" in value:
        import capo_amplifygen3.types.environment_backend_config_request

        out["Backend"] = (
            capo_amplifygen3.types.environment_backend_config_request.serialize_json(
                value["backend"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateEnvironmentRequest:
    out: CreateEnvironmentRequest = {}  # type: ignore[typeddict-item]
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
        import capo_amplifygen3.types.environment_source_config_request

        out["source_config"] = (
            capo_amplifygen3.types.environment_source_config_request.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("GradualRolloutConfig") is not None:
        import capo_amplifygen3.types.gradual_rollout_config

        out["gradual_rollout_config"] = (
            capo_amplifygen3.types.gradual_rollout_config.deserialize_json(
                data["GradualRolloutConfig"]
            )
        )
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map.deserialize_json(data["Tags"])
    if data.get("Web") is not None:
        import capo_amplifygen3.types.environment_web_config_request

        out["web"] = (
            capo_amplifygen3.types.environment_web_config_request.deserialize_json(
                data["Web"]
            )
        )
    if data.get("NetworkConfig") is not None:
        import capo_amplifygen3.types.environment_network_config_request

        out["network_config"] = (
            capo_amplifygen3.types.environment_network_config_request.deserialize_json(
                data["NetworkConfig"]
            )
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.environment_backend_config_request

        out["backend"] = (
            capo_amplifygen3.types.environment_backend_config_request.deserialize_json(
                data["Backend"]
            )
        )
    return out
