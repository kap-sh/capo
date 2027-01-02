"""Generated from Smithy shape ``com.amazonaws.health#awsAccountIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.account_id

awsAccountIdsList: TypeAlias = list["capo_health.types.account_id.accountId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: awsAccountIdsList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: awsAccountIdsList) -> list:
    return list(value)
