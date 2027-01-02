"""Generated from Smithy shape ``com.amazonaws.route53domains#ListOperationsSortAttributeName``."""

from typing import Literal, TypeAlias

ListOperationsSortAttributeName: TypeAlias = Literal["SubmittedDate",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOperationsSortAttributeName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOperationsSortAttributeName) -> str:
    return value
