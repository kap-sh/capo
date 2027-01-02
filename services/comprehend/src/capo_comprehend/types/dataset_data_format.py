"""Generated from Smithy shape ``com.amazonaws.comprehend#DatasetDataFormat``."""

from typing import Literal, TypeAlias

DatasetDataFormat: TypeAlias = Literal[
    "COMPREHEND_CSV",
    "AUGMENTED_MANIFEST",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatasetDataFormat) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DatasetDataFormat) -> str:
    return value
