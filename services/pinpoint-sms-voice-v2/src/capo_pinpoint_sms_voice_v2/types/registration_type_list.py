"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_type

RegistrationTypeList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_type.RegistrationType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegistrationTypeList) -> list:
    return list(value)
