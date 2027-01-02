"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#AccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.account_id

AccountIds: TypeAlias = list["capo_compute_optimizer.types.account_id.AccountId"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AccountIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccountIds) -> list:
    return list(value)
