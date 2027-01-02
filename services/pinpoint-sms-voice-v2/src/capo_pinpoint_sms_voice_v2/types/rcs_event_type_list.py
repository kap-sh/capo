"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RcsEventTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.rcs_event_type

RcsEventTypeList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.rcs_event_type.RcsEventType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RcsEventTypeList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> RcsEventTypeList:
    return [item for item in data if item is not None]
