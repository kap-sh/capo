"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceTypeOption``."""

from typing import Literal, TypeAlias

ServiceTypeOption: TypeAlias = Literal["HTTP",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceTypeOption) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceTypeOption) -> str:
    return value
