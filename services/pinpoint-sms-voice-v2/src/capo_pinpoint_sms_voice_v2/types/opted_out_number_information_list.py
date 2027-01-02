"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#OptedOutNumberInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.opted_out_number_information

OptedOutNumberInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.opted_out_number_information.OptedOutNumberInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OptedOutNumberInformationList:
    import capo_pinpoint_sms_voice_v2.types.opted_out_number_information

    out: OptedOutNumberInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.opted_out_number_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
