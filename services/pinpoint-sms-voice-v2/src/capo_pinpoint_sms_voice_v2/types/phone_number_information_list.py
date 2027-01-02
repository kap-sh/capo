"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#PhoneNumberInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.phone_number_information

PhoneNumberInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.phone_number_information.PhoneNumberInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PhoneNumberInformationList:
    import capo_pinpoint_sms_voice_v2.types.phone_number_information

    out: PhoneNumberInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.phone_number_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
