"""Generated from Smithy shape ``com.amazonaws.cloudwatch#Statistic``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

Statistic: TypeAlias = Literal[
    "SampleCount",
    "Average",
    "Sum",
    "Minimum",
    "Maximum",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Statistic) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> Statistic:
    return cast(Statistic, data)


# --- awsQuery ser/de ---
def _to_query_text(value: Statistic) -> str:
    return value


def _from_query_text(text: str) -> Statistic:
    return cast(Statistic, text)


def _serialize_query(
    value: Statistic, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> Statistic:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Statistic) -> str:
    return value


def _deserialize_cbor(data: str) -> Statistic:
    return cast(Statistic, data)
