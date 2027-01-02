"""Generated from Smithy shape ``com.amazonaws.greengrassv2#DeploymentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.deployment

DeploymentList: TypeAlias = list["capo_greengrassv2.types.deployment.Deployment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeploymentList:
    import capo_greengrassv2.types.deployment

    out: DeploymentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrassv2.types.deployment._deserialize_json(item))
    return out
