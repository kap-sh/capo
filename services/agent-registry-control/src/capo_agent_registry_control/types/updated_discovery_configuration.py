"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedDiscoveryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_authorizer_configuration


class UpdatedDiscoveryConfiguration(TypedDict, closed=True):
    authorizer_configuration: NotRequired[
        "capo_agent_registry_control.types.updated_authorizer_configuration.UpdatedAuthorizerConfiguration"
    ]
    """<p>Authorization configuration for the registry, with PATCH semantics</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedDiscoveryConfiguration) -> dict:
    out: dict = {}
    if "authorizer_configuration" in value:
        import capo_agent_registry_control.types.updated_authorizer_configuration

        out["authorizerConfiguration"] = (
            capo_agent_registry_control.types.updated_authorizer_configuration._serialize_json(
                value["authorizer_configuration"]
            )
        )
    return out
