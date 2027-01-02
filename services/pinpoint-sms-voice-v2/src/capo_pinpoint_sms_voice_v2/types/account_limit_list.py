"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#AccountLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.account_limit

AccountLimitList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.account_limit.AccountLimit"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AccountLimitList:
    import capo_pinpoint_sms_voice_v2.types.account_limit

    out: AccountLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.account_limit._deserialize_aws_json_1_0(
                item
            )
        )
    return out
