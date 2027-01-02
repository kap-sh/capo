"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentTriggerEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_trigger_event

DeploymentTriggerEvents: TypeAlias = list[
    "capo_amplifygen3.types.deployment_trigger_event.DeploymentTriggerEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentTriggerEvents) -> list:
    import capo_amplifygen3.types.deployment_trigger_event

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.deployment_trigger_event._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DeploymentTriggerEvents:
    import capo_amplifygen3.types.deployment_trigger_event

    out: DeploymentTriggerEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.deployment_trigger_event._deserialize_json(item)
        )
    return out
