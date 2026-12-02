"""Generated from Smithy shape ``com.amazonaws.wafv2#EventTimelineEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.event_timeline_entry

EventTimelineEntryList: TypeAlias = list[
    "capo_wafv2.types.event_timeline_entry.EventTimelineEntry"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventTimelineEntryList) -> list:
    import capo_wafv2.types.event_timeline_entry

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.event_timeline_entry.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> EventTimelineEntryList:
    import capo_wafv2.types.event_timeline_entry

    out: EventTimelineEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.event_timeline_entry.deserialize_aws_json_1_1(item))
    return out
