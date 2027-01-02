"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_filter

RegistrationFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_filter.RegistrationFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegistrationFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.registration_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
