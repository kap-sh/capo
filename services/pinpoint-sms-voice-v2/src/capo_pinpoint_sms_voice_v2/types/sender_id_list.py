"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SenderIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.sender_id_and_country

SenderIdList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.sender_id_and_country.SenderIdAndCountry"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SenderIdList) -> list:
    import capo_pinpoint_sms_voice_v2.types.sender_id_and_country

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.sender_id_and_country._serialize_aws_json_1_0(
                item
            )
        )
    return out
