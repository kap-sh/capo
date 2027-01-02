"""Generated from Smithy shape ``com.amazonaws.health#EventTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_type

EventTypeList: TypeAlias = list["capo_health.types.event_type.EventType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EventTypeList:
    import capo_health.types.event_type

    out: EventTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_type._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EventTypeList:
    import capo_health.types.event_type

    out: EventTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.event_type._deserialize_cbor(item))
    return out
