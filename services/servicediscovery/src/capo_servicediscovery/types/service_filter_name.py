"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceFilterName``."""

from typing import Literal, TypeAlias

ServiceFilterName: TypeAlias = Literal[
    "NAMESPACE_ID",
    "RESOURCE_OWNER",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceFilterName) -> str:
    return value
