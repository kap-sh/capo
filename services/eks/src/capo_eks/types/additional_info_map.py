"""Generated from Smithy shape ``com.amazonaws.eks#AdditionalInfoMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.string

AdditionalInfoMap: TypeAlias = dict[
    "capo_eks.types.string.String", "capo_eks.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdditionalInfoMap:
    out: AdditionalInfoMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
