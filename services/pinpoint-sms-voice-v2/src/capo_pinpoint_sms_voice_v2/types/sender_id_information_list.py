"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SenderIdInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.sender_id_information

SenderIdInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.sender_id_information.SenderIdInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SenderIdInformationList:
    import capo_pinpoint_sms_voice_v2.types.sender_id_information

    out: SenderIdInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.sender_id_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
