"""Generated from Smithy shape ``com.amazonaws.eks#FargateProfileSelectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.fargate_profile_selector

FargateProfileSelectors: TypeAlias = list[
    "capo_eks.types.fargate_profile_selector.FargateProfileSelector"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FargateProfileSelectors) -> list:
    import capo_eks.types.fargate_profile_selector

    out: list = []
    for item in value:
        out.append(capo_eks.types.fargate_profile_selector._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FargateProfileSelectors:
    import capo_eks.types.fargate_profile_selector

    out: FargateProfileSelectors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.fargate_profile_selector._deserialize_json(item))
    return out
