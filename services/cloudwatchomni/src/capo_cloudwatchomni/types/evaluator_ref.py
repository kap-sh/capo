"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvaluatorRef``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_identifier


class EvaluatorRef(TypedDict, closed=True):
    evaluator_id: "capo_cloudwatchomni.types.evaluator_identifier.EvaluatorIdentifier"
    """The ID of the evaluator. Must be one of the run's evaluators."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EvaluatorRef) -> dict:
    out: dict = {}
    out["evaluatorId"] = value["evaluator_id"]
    return out


def _deserialize_cbor(data: dict) -> EvaluatorRef:
    out: EvaluatorRef = {}  # type: ignore[typeddict-item]
    if data.get("evaluatorId") is not None:
        out["evaluator_id"] = data["evaluatorId"]
    else:
        out["evaluator_id"] = ""
    return out
