"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetectorType``."""

from typing import Literal, TypeAlias

AnomalyDetectorType: TypeAlias = Literal[
    "SINGLE_METRIC",
    "METRIC_MATH",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AnomalyDetectorType) -> str:
    return value


# --- awsQuery ser/de ---
def _to_query_text(value: AnomalyDetectorType) -> str:
    return value


def _serialize_query(
    value: AnomalyDetectorType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnomalyDetectorType) -> str:
    return value
