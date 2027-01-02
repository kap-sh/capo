"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentAliasConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_alias_routing_mode


class EnvironmentAliasConfig(TypedDict, closed=True):
    routing_mode: NotRequired[
        "capo_amplifygen3.types.environment_alias_routing_mode.EnvironmentAliasRoutingMode"
    ]
    """<p>How the environment alias routes traffic to deployments.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentAliasConfig) -> dict:
    out: dict = {}
    if "routing_mode" in value:
        import capo_amplifygen3.types.environment_alias_routing_mode

        out["RoutingMode"] = (
            capo_amplifygen3.types.environment_alias_routing_mode._serialize_json(
                value["routing_mode"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EnvironmentAliasConfig:
    out: EnvironmentAliasConfig = {}  # type: ignore[typeddict-item]
    if data.get("RoutingMode") is not None:
        import capo_amplifygen3.types.environment_alias_routing_mode

        out["routing_mode"] = (
            capo_amplifygen3.types.environment_alias_routing_mode._deserialize_json(
                data["RoutingMode"]
            )
        )
    return out
