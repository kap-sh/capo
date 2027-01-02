"""Generated from Smithy shape ``com.amazonaws.fsx#EventTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.event_type

EventTypes: TypeAlias = list["capo_fsx.types.event_type.EventType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventTypes) -> list:
    import capo_fsx.types.event_type

    out: list = []
    for item in value:
        out.append(capo_fsx.types.event_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> EventTypes:
    import capo_fsx.types.event_type

    out: EventTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.event_type._deserialize_aws_json_1_1(item))
    return out
