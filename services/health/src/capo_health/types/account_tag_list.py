"""Generated from Smithy shape ``com.amazonaws.health#AccountTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.account_tag

AccountTagList: TypeAlias = list["capo_health.types.account_tag.AccountTag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountTagList:
    import capo_health.types.account_tag

    out: AccountTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.account_tag._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AccountTagList:
    import capo_health.types.account_tag

    out: AccountTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.account_tag._deserialize_cbor(item))
    return out
