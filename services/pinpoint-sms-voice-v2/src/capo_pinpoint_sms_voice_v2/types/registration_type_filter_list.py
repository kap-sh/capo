"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationTypeFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_type_filter

RegistrationTypeFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_type_filter.RegistrationTypeFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RegistrationTypeFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.registration_type_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_type_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
