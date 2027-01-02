"""Generated from Smithy shape ``com.amazonaws.route53domains#ListDomainsAttributeName``."""

from typing import Literal, TypeAlias

ListDomainsAttributeName: TypeAlias = Literal[
    "DomainName",
    "Expiry",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListDomainsAttributeName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListDomainsAttributeName) -> str:
    return value
