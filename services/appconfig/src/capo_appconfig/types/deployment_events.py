"""Generated from Smithy shape ``com.amazonaws.appconfig#DeploymentEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.deployment_event

DeploymentEvents: TypeAlias = list[
    "capo_appconfig.types.deployment_event.DeploymentEvent"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DeploymentEvents:
    import capo_appconfig.types.deployment_event

    out: DeploymentEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.deployment_event.deserialize_json(item))
    return out
