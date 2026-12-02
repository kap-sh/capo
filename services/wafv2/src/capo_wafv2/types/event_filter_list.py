"""Generated from Smithy shape ``com.amazonaws.wafv2#EventFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_filter

EventFilterList: TypeAlias = list["capo_wafv2.types.event_filter.EventFilter"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventFilterList) -> list:
    import capo_wafv2.types.event_filter

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.event_filter.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> EventFilterList:
    import capo_wafv2.types.event_filter

    out: EventFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.event_filter.deserialize_aws_json_1_1(item))
    return out
