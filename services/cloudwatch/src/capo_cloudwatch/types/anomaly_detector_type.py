"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetectorType``."""

from typing import Literal, TypeAlias

AnomalyDetectorType: TypeAlias = Literal[
    "SINGLE_METRIC",
    "METRIC_MATH",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AnomalyDetectorType) -> str:
    return value


# --- awsQuery ser/de ---
def to_query_text(value: AnomalyDetectorType) -> str:
    return value


def serialize_query(
    value: AnomalyDetectorType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AnomalyDetectorType) -> str:
    return value
