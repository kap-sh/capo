"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#AccountInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.account_info

AccountInfoList: TypeAlias = list[
    "capo_compute_optimizer_automation.types.account_info.AccountInfo"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AccountInfoList:
    import capo_compute_optimizer_automation.types.account_info

    out: AccountInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.account_info._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AccountInfoList:
    import capo_compute_optimizer_automation.types.account_info

    out: AccountInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.account_info._deserialize_cbor(item)
        )
    return out
