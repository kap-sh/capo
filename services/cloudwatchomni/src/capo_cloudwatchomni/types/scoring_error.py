"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ScoringError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.scoring_error_code


class ScoringError(TypedDict, closed=True):
    code: "capo_cloudwatchomni.types.scoring_error_code.ScoringErrorCode"
    """The reason the evaluator produced no result."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ScoringError) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.scoring_error_code

    out["code"] = capo_cloudwatchomni.types.scoring_error_code._serialize_cbor(
        value["code"]
    )
    return out
