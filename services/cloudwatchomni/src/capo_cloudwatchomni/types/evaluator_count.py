"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvaluatorCount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_identifier


class EvaluatorCount(TypedDict, closed=True):
    evaluator_id: "capo_cloudwatchomni.types.evaluator_identifier.EvaluatorIdentifier"
    """The ID of the evaluator."""
    count: "int"
    """For regressedScores, the number of cases the target scored worse than the control on this evaluator."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvaluatorCount) -> dict:
    out: dict = {}
    out["evaluatorId"] = value["evaluator_id"]
    out["count"] = value["count"]
    return out


def deserialize_cbor(data: dict) -> EvaluatorCount:
    out: EvaluatorCount = {}  # type: ignore[typeddict-item]
    if data.get("evaluatorId") is not None:
        out["evaluator_id"] = data["evaluatorId"]
    else:
        out["evaluator_id"] = ""
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    return out
