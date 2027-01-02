"""Generated from Smithy shape ``com.amazonaws.eks#AutoScalingGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.auto_scaling_group

AutoScalingGroupList: TypeAlias = list[
    "capo_eks.types.auto_scaling_group.AutoScalingGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutoScalingGroupList:
    import capo_eks.types.auto_scaling_group

    out: AutoScalingGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.auto_scaling_group._deserialize_json(item))
    return out
