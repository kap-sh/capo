"""Generated from Smithy shape ``com.amazonaws.mturk#EventTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.event_type

EventTypeList: TypeAlias = list["capo_mturk.types.event_type.EventType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventTypeList) -> list:
    import capo_mturk.types.event_type

    out: list = []
    for item in value:
        out.append(capo_mturk.types.event_type._serialize_aws_json_1_1(item))
    return out
