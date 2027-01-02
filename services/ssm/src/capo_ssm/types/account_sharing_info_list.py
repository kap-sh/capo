"""Generated from Smithy shape ``com.amazonaws.ssm#AccountSharingInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.account_sharing_info

AccountSharingInfoList: TypeAlias = list[
    "capo_ssm.types.account_sharing_info.AccountSharingInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountSharingInfoList:
    import capo_ssm.types.account_sharing_info

    out: AccountSharingInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.account_sharing_info._deserialize_aws_json_1_1(item))
    return out
