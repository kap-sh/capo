"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ScoringErrorCode``."""

from typing import Literal, TypeAlias

"""Why an evaluator produced no result for a case."""
ScoringErrorCode: TypeAlias = Literal[
    "SCORING_THROTTLED",
    "SCORING_ERROR",
    "EVALUATOR_ERROR",
    "SPANS_MISSING",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ScoringErrorCode) -> str:
    return value
