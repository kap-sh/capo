"""Generated from Smithy shape ``com.amazonaws.cloudwatch#EvaluationState``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

EvaluationState: TypeAlias = Literal[
    "PARTIAL_DATA",
    "EVALUATION_FAILURE",
    "EVALUATION_ERROR",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> EvaluationState:
    return cast(EvaluationState, data)


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> EvaluationState:
    return cast(EvaluationState, text)


def _deserialize_query(el: Element) -> EvaluationState:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> EvaluationState:
    return cast(EvaluationState, data)
