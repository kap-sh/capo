"""Generated from Smithy shape ``com.amazonaws.networkfirewall#DNSExpiryExceptionPolicy``."""

from typing import Literal, TypeAlias, cast

DNSExpiryExceptionPolicy: TypeAlias = Literal[
    "REJECT",
    "DROP",
    "CONTINUE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DNSExpiryExceptionPolicy) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DNSExpiryExceptionPolicy:
    return cast(DNSExpiryExceptionPolicy, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DNSExpiryExceptionPolicy) -> str:
    return value


def _deserialize_cbor(data: str) -> DNSExpiryExceptionPolicy:
    return cast(DNSExpiryExceptionPolicy, data)
