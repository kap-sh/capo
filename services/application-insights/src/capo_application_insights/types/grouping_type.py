"""Generated from Smithy shape ``com.amazonaws.applicationinsights#GroupingType``."""

from typing import Literal, TypeAlias

GroupingType: TypeAlias = Literal["ACCOUNT_BASED",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroupingType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GroupingType) -> str:
    return value
