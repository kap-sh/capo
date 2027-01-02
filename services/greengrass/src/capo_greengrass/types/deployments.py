"""Generated from Smithy shape ``com.amazonaws.greengrass#Deployments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.deployment

Deployments: TypeAlias = list["capo_greengrass.types.deployment.Deployment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Deployments:
    import capo_greengrass.types.deployment

    out: Deployments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.deployment._deserialize_json(item))
    return out
