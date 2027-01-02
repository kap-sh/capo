"""Generated from Smithy shape ``com.amazonaws.servicecatalog#CopyOption``."""

from typing import Literal, TypeAlias

CopyOption: TypeAlias = Literal["CopyTags",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CopyOption) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CopyOption) -> str:
    return value
