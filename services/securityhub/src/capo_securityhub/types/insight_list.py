"""Generated from Smithy shape ``com.amazonaws.securityhub#InsightList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.insight

InsightList: TypeAlias = list["capo_securityhub.types.insight.Insight"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightList:
    import capo_securityhub.types.insight

    out: InsightList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.insight._deserialize_json(item))
    return out
