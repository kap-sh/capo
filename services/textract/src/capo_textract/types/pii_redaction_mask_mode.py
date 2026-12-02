"""Generated from Smithy shape ``com.amazonaws.textract#PIIRedactionMaskMode``."""

from typing import Literal, TypeAlias, cast

PIIRedactionMaskMode: TypeAlias = Literal[
    "PII",
    "ENTITY_TYPE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PIIRedactionMaskMode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> PIIRedactionMaskMode:
    return cast(PIIRedactionMaskMode, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PIIRedactionMaskMode) -> str:
    return value


def deserialize_cbor(data: str) -> PIIRedactionMaskMode:
    return cast(PIIRedactionMaskMode, data)
