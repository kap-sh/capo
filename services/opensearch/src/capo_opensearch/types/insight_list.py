"""Generated from Smithy shape ``com.amazonaws.opensearch#InsightList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.insight

InsightList: TypeAlias = list["capo_opensearch.types.insight.Insight"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightList:
    import capo_opensearch.types.insight

    out: InsightList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.insight._deserialize_json(item))
    return out
