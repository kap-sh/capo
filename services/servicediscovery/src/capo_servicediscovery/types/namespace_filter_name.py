"""Generated from Smithy shape ``com.amazonaws.servicediscovery#NamespaceFilterName``."""

from typing import Literal, TypeAlias

NamespaceFilterName: TypeAlias = Literal[
    "TYPE",
    "NAME",
    "HTTP_NAME",
    "RESOURCE_OWNER",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NamespaceFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NamespaceFilterName) -> str:
    return value
