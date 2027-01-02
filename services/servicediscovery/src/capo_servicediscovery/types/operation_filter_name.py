"""Generated from Smithy shape ``com.amazonaws.servicediscovery#OperationFilterName``."""

from typing import Literal, TypeAlias

OperationFilterName: TypeAlias = Literal[
    "NAMESPACE_ID",
    "SERVICE_ID",
    "STATUS",
    "TYPE",
    "UPDATE_DATE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OperationFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OperationFilterName) -> str:
    return value
