"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SpendLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.spend_limit

SpendLimitList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.spend_limit.SpendLimit"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SpendLimitList:
    import capo_pinpoint_sms_voice_v2.types.spend_limit

    out: SpendLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.spend_limit._deserialize_aws_json_1_0(item)
        )
    return out
