"""Generated from Smithy shape ``com.amazonaws.cloudtrail#InsightSelectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.insight_selector

InsightSelectors: TypeAlias = list[
    "capo_cloudtrail.types.insight_selector.InsightSelector"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InsightSelectors) -> list:
    import capo_cloudtrail.types.insight_selector

    out: list = []
    for item in value:
        out.append(capo_cloudtrail.types.insight_selector._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> InsightSelectors:
    import capo_cloudtrail.types.insight_selector

    out: InsightSelectors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.insight_selector._deserialize_aws_json_1_1(item)
        )
    return out
