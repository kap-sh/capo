"""Generated from Smithy shape ``com.amazonaws.acmpca#PolicyQualifierId``."""

from typing import Literal, TypeAlias

PolicyQualifierId: TypeAlias = Literal["CPS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PolicyQualifierId) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PolicyQualifierId) -> str:
    return value
