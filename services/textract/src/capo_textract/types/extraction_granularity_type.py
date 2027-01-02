"""Generated from Smithy shape ``com.amazonaws.textract#ExtractionGranularityType``."""

from typing import Literal, TypeAlias, cast

ExtractionGranularityType: TypeAlias = Literal[
    "DOCUMENT",
    "PAGE",
    "ELEMENT",
    "WORD",
    "LINE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtractionGranularityType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ExtractionGranularityType:
    return cast(ExtractionGranularityType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExtractionGranularityType) -> str:
    return value


def _deserialize_cbor(data: str) -> ExtractionGranularityType:
    return cast(ExtractionGranularityType, data)
