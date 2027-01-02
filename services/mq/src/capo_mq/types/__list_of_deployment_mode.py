"""Generated from Smithy shape ``com.amazonaws.mq#__listOfDeploymentMode``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.deployment_mode

__listOfDeploymentMode: TypeAlias = list["capo_mq.types.deployment_mode.DeploymentMode"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfDeploymentMode:
    import capo_mq.types.deployment_mode

    out: __listOfDeploymentMode = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.deployment_mode._deserialize_json(item))
    return out
