"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#AccountAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.account_attribute

AccountAttributeList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.account_attribute.AccountAttribute"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AccountAttributeList:
    import capo_pinpoint_sms_voice_v2.types.account_attribute

    out: AccountAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.account_attribute._deserialize_aws_json_1_0(
                item
            )
        )
    return out
