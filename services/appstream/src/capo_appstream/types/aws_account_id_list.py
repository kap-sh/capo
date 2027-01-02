"""Generated from Smithy shape ``com.amazonaws.appstream#AwsAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.aws_account_id

AwsAccountIdList: TypeAlias = list["capo_appstream.types.aws_account_id.AwsAccountId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AwsAccountIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AwsAccountIdList) -> list:
    return list(value)
