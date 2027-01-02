"""Generated from Smithy shape ``com.amazonaws.wafv2#EventDetailSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_detail_summary

EventDetailSummaryList: TypeAlias = list[
    "capo_wafv2.types.event_detail_summary.EventDetailSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventDetailSummaryList:
    import capo_wafv2.types.event_detail_summary

    out: EventDetailSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.event_detail_summary._deserialize_aws_json_1_1(item)
        )
    return out
