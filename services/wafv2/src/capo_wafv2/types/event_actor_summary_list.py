"""Generated from Smithy shape ``com.amazonaws.wafv2#EventActorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_actor_summary

EventActorSummaryList: TypeAlias = list[
    "capo_wafv2.types.event_actor_summary.EventActorSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventActorSummaryList) -> list:
    import capo_wafv2.types.event_actor_summary

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.event_actor_summary.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> EventActorSummaryList:
    import capo_wafv2.types.event_actor_summary

    out: EventActorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.event_actor_summary.deserialize_aws_json_1_1(item))
    return out
