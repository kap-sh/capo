"""Generated from Smithy shape ``com.amazonaws.eks#DeprecationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.deprecation_detail

DeprecationDetails: TypeAlias = list[
    "capo_eks.types.deprecation_detail.DeprecationDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeprecationDetails:
    import capo_eks.types.deprecation_detail

    out: DeprecationDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.deprecation_detail._deserialize_json(item))
    return out
