"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ScoringErrorCode``."""

from typing import Literal, TypeAlias, cast

"""Why an evaluator produced no result for a case."""
ScoringErrorCode: TypeAlias = Literal[
    "SCORING_THROTTLED",
    "SCORING_ERROR",
    "EVALUATOR_ERROR",
    "SPANS_MISSING",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ScoringErrorCode) -> str:
    return value


def deserialize_cbor(data: str) -> ScoringErrorCode:
    return cast(ScoringErrorCode, data)
