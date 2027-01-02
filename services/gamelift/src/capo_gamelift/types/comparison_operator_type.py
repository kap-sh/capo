"""Generated from Smithy shape ``com.amazonaws.gamelift#ComparisonOperatorType``."""

from typing import Literal, TypeAlias, cast

ComparisonOperatorType: TypeAlias = Literal[
    "GreaterThanOrEqualToThreshold",
    "GreaterThanThreshold",
    "LessThanThreshold",
    "LessThanOrEqualToThreshold",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComparisonOperatorType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ComparisonOperatorType:
    return cast(ComparisonOperatorType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ComparisonOperatorType) -> str:
    return value


def _deserialize_cbor(data: str) -> ComparisonOperatorType:
    return cast(ComparisonOperatorType, data)
