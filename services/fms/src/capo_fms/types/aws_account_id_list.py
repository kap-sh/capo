"""Generated from Smithy shape ``com.amazonaws.fms#AWSAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.aws_account_id

AWSAccountIdList: TypeAlias = list["capo_fms.types.aws_account_id.AWSAccountId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AWSAccountIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AWSAccountIdList) -> list:
    return list(value)
