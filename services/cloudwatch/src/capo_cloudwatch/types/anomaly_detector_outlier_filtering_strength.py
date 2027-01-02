"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetectorOutlierFilteringStrength``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

AnomalyDetectorOutlierFilteringStrength: TypeAlias = Literal[
    "MINIMAL",
    "MODERATE",
    "STRICT",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AnomalyDetectorOutlierFilteringStrength) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> AnomalyDetectorOutlierFilteringStrength:
    return cast(AnomalyDetectorOutlierFilteringStrength, data)


# --- awsQuery ser/de ---
def _to_query_text(value: AnomalyDetectorOutlierFilteringStrength) -> str:
    return value


def _from_query_text(text: str) -> AnomalyDetectorOutlierFilteringStrength:
    return cast(AnomalyDetectorOutlierFilteringStrength, text)


def _serialize_query(
    value: AnomalyDetectorOutlierFilteringStrength,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AnomalyDetectorOutlierFilteringStrength:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnomalyDetectorOutlierFilteringStrength) -> str:
    return value


def _deserialize_cbor(data: str) -> AnomalyDetectorOutlierFilteringStrength:
    return cast(AnomalyDetectorOutlierFilteringStrength, data)
