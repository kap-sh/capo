"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#EventTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.event_type

EventTypeList: TypeAlias = list["capo_pinpoint_sms_voice_v2.types.event_type.EventType"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EventTypeList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> EventTypeList:
    return [item for item in data if item is not None]
