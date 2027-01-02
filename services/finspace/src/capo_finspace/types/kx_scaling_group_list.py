"""Generated from Smithy shape ``com.amazonaws.finspace#KxScalingGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_scaling_group

KxScalingGroupList: TypeAlias = list[
    "capo_finspace.types.kx_scaling_group.KxScalingGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxScalingGroupList:
    import capo_finspace.types.kx_scaling_group

    out: KxScalingGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_scaling_group._deserialize_json(item))
    return out
