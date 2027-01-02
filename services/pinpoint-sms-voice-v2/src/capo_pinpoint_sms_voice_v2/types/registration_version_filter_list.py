"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationVersionFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_version_filter

RegistrationVersionFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_version_filter.RegistrationVersionFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegistrationVersionFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.registration_version_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_version_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
