"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#VerifiedDestinationNumberInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.verified_destination_number_information

VerifiedDestinationNumberInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.verified_destination_number_information.VerifiedDestinationNumberInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VerifiedDestinationNumberInformationList:
    import capo_pinpoint_sms_voice_v2.types.verified_destination_number_information

    out: VerifiedDestinationNumberInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.verified_destination_number_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
