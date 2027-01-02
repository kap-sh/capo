"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#AvailablePhoneNumberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.phone_number

AvailablePhoneNumberList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.phone_number.PhoneNumber"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AvailablePhoneNumberList:
    return [item for item in data if item is not None]
