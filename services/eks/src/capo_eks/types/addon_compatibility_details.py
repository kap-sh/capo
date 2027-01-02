"""Generated from Smithy shape ``com.amazonaws.eks#AddonCompatibilityDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.addon_compatibility_detail

AddonCompatibilityDetails: TypeAlias = list[
    "capo_eks.types.addon_compatibility_detail.AddonCompatibilityDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AddonCompatibilityDetails:
    import capo_eks.types.addon_compatibility_detail

    out: AddonCompatibilityDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.addon_compatibility_detail._deserialize_json(item))
    return out
