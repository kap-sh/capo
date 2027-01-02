"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetectorStateValue``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

AnomalyDetectorStateValue: TypeAlias = Literal[
    "PENDING_TRAINING",
    "TRAINED_INSUFFICIENT_DATA",
    "TRAINED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> AnomalyDetectorStateValue:
    return cast(AnomalyDetectorStateValue, data)


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AnomalyDetectorStateValue:
    return cast(AnomalyDetectorStateValue, text)


def _deserialize_query(el: Element) -> AnomalyDetectorStateValue:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AnomalyDetectorStateValue:
    return cast(AnomalyDetectorStateValue, data)
