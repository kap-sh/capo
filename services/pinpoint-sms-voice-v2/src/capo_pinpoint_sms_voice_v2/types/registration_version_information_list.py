"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationVersionInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_version_information

RegistrationVersionInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_version_information.RegistrationVersionInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RegistrationVersionInformationList:
    import capo_pinpoint_sms_voice_v2.types.registration_version_information

    out: RegistrationVersionInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_version_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
