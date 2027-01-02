"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#OptedOutNumberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.phone_number

OptedOutNumberList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.phone_number.PhoneNumber"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OptedOutNumberList) -> list:
    return list(value)
