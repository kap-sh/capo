"""Generated from Smithy shape ``com.amazonaws.textract#SensitiveDataDetectionMode``."""

from typing import Literal, TypeAlias, cast

SensitiveDataDetectionMode: TypeAlias = Literal[
    "DETECTION",
    "DETECTION_AND_REDACTION",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SensitiveDataDetectionMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SensitiveDataDetectionMode:
    return cast(SensitiveDataDetectionMode, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SensitiveDataDetectionMode) -> str:
    return value


def _deserialize_cbor(data: str) -> SensitiveDataDetectionMode:
    return cast(SensitiveDataDetectionMode, data)
