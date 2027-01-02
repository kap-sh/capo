"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceType``."""

from typing import Literal, TypeAlias, cast

ServiceType: TypeAlias = Literal[
    "HTTP",
    "DNS_HTTP",
    "DNS",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ServiceType:
    return cast(ServiceType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ServiceType:
    return cast(ServiceType, data)
