"""Generated from Smithy shape ``com.amazonaws.wafv2#EventDetailSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_detail_summary

EventDetailSummaryList: TypeAlias = list[
    "capo_wafv2.types.event_detail_summary.EventDetailSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventDetailSummaryList) -> list:
    import capo_wafv2.types.event_detail_summary

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.event_detail_summary.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> EventDetailSummaryList:
    import capo_wafv2.types.event_detail_summary

    out: EventDetailSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.event_detail_summary.deserialize_aws_json_1_1(item))
    return out
