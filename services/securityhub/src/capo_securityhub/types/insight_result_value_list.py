"""Generated from Smithy shape ``com.amazonaws.securityhub#InsightResultValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.insight_result_value

InsightResultValueList: TypeAlias = list[
    "capo_securityhub.types.insight_result_value.InsightResultValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightResultValueList:
    import capo_securityhub.types.insight_result_value

    out: InsightResultValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.insight_result_value._deserialize_json(item))
    return out
