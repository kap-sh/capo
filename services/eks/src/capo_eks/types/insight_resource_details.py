"""Generated from Smithy shape ``com.amazonaws.eks#InsightResourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.insight_resource_detail

InsightResourceDetails: TypeAlias = list[
    "capo_eks.types.insight_resource_detail.InsightResourceDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightResourceDetails:
    import capo_eks.types.insight_resource_detail

    out: InsightResourceDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.insight_resource_detail._deserialize_json(item))
    return out
