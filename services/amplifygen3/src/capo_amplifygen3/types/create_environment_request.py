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
def _serialize_json(value: CreateEnvironmentRequest) -> dict:
    out: dict = {}
    out["EnvironmentName"] = value["environment_name"]
    out["EnvironmentRoleArn"] = value["environment_role_arn"]
    if "environment_role_permission_mode" in value:
        import capo_amplifygen3.types.environment_role_permission_mode

        out["EnvironmentRolePermissionMode"] = (
            capo_amplifygen3.types.environment_role_permission_mode._serialize_json(
                value["environment_role_permission_mode"]
            )
        )
    if "source_config" in value:
        import capo_amplifygen3.types.environment_source_config_request

        out["SourceConfig"] = (
            capo_amplifygen3.types.environment_source_config_request._serialize_json(
                value["source_config"]
            )
        )
    if "gradual_rollout_config" in value:
        import capo_amplifygen3.types.gradual_rollout_config

        out["GradualRolloutConfig"] = (
            capo_amplifygen3.types.gradual_rollout_config._serialize_json(
                value["gradual_rollout_config"]
            )
        )
    if "tags" in value:
        import capo_amplifygen3.types.tag_map

        out["Tags"] = capo_amplifygen3.types.tag_map._serialize_json(value["tags"])
    if "web" in value:
        import capo_amplifygen3.types.environment_web_config_request

        out["Web"] = (
            capo_amplifygen3.types.environment_web_config_request._serialize_json(
                value["web"]
            )
        )
    if "network_config" in value:
        import capo_amplifygen3.types.environment_network_config_request

        out["NetworkConfig"] = (
            capo_amplifygen3.types.environment_network_config_request._serialize_json(
                value["network_config"]
            )
        )
    if "backend" in value:
        import capo_amplifygen3.types.environment_backend_config_request

        out["Backend"] = (
            capo_amplifygen3.types.environment_backend_config_request._serialize_json(
                value["backend"]
            )
        )
    return out
