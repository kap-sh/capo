"""Generated from Smithy shape ``com.amazonaws.servicediscovery#NamespaceType``."""

from typing import Literal, TypeAlias, cast

NamespaceType: TypeAlias = Literal[
    "DNS_PUBLIC",
    "DNS_PRIVATE",
    "HTTP",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> NamespaceType:
    return cast(NamespaceType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> NamespaceType:
    return cast(NamespaceType, data)
