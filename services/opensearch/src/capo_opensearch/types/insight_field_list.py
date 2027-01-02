"""Generated from Smithy shape ``com.amazonaws.opensearch#InsightFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.insight_field

InsightFieldList: TypeAlias = list["capo_opensearch.types.insight_field.InsightField"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightFieldList:
    import capo_opensearch.types.insight_field

    out: InsightFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.insight_field._deserialize_json(item))
    return out
