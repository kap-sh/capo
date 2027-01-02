"""Generated from Smithy shape ``com.amazonaws.greengrassv2#EffectiveDeploymentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.effective_deployment

EffectiveDeploymentsList: TypeAlias = list[
    "capo_greengrassv2.types.effective_deployment.EffectiveDeployment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EffectiveDeploymentsList:
    import capo_greengrassv2.types.effective_deployment

    out: EffectiveDeploymentsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrassv2.types.effective_deployment._deserialize_json(item))
    return out
