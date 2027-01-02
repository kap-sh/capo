"""Generated from Smithy shape ``com.amazonaws.textract#OutputTextFormatType``."""

from typing import Literal, TypeAlias, cast

OutputTextFormatType: TypeAlias = Literal[
    "PLAIN_TEXT",
    "MARKDOWN",
    "HTML",
    "CSV",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OutputTextFormatType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> OutputTextFormatType:
    return cast(OutputTextFormatType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OutputTextFormatType) -> str:
    return value


def _deserialize_cbor(data: str) -> OutputTextFormatType:
    return cast(OutputTextFormatType, data)
