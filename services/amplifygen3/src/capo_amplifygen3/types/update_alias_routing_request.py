"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateAliasRoutingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.alias_name
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.gradual_rollout_config
    import capo_amplifygen3.types.routing_config


class UpdateAliasRoutingRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    alias_name: "capo_amplifygen3.types.alias_name.AliasName"
    """<p>The name of the alias.</p>"""
    routing_config: "capo_amplifygen3.types.routing_config.RoutingConfig"
    """<p>The traffic routing configuration to apply to the alias.</p>"""
    gradual_rollout_config: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
    ]
    """<p>The gradual rollout settings to apply to the alias.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAliasRoutingRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.routing_config

    out["RoutingConfig"] = capo_amplifygen3.types.routing_config._serialize_json(
        value["routing_config"]
    )
    if "gradual_rollout_config" in value:
        import capo_amplifygen3.types.gradual_rollout_config

        out["GradualRolloutConfig"] = (
            capo_amplifygen3.types.gradual_rollout_config._serialize_json(
                value["gradual_rollout_config"]
            )
        )
    return out
