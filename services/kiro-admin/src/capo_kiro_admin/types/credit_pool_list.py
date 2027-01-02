"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreditPoolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.credit_pool

CreditPoolList: TypeAlias = list["capo_kiro_admin.types.credit_pool.CreditPool"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CreditPoolList:
    import capo_kiro_admin.types.credit_pool

    out: CreditPoolList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.credit_pool._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CreditPoolList:
    import capo_kiro_admin.types.credit_pool

    out: CreditPoolList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.credit_pool._deserialize_cbor(item))
    return out
