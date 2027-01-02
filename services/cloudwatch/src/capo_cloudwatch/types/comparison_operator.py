"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ComparisonOperator``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

ComparisonOperator: TypeAlias = Literal[
    "GreaterThanOrEqualToThreshold",
    "GreaterThanThreshold",
    "LessThanThreshold",
    "LessThanOrEqualToThreshold",
    "LessThanLowerOrGreaterThanUpperThreshold",
    "LessThanLowerThreshold",
    "GreaterThanUpperThreshold",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ComparisonOperator) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ComparisonOperator:
    return cast(ComparisonOperator, data)


# --- awsQuery ser/de ---
def _to_query_text(value: ComparisonOperator) -> str:
    return value


def _from_query_text(text: str) -> ComparisonOperator:
    return cast(ComparisonOperator, text)


def _serialize_query(
    value: ComparisonOperator, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ComparisonOperator:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ComparisonOperator) -> str:
    return value


def _deserialize_cbor(data: str) -> ComparisonOperator:
    return cast(ComparisonOperator, data)
