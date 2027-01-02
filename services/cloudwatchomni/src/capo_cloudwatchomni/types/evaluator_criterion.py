"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvaluatorCriterion``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_identifier
    import capo_cloudwatchomni.types.rule_threshold


class EvaluatorCriterion(TypedDict, closed=True):
    evaluator_id: "capo_cloudwatchomni.types.evaluator_identifier.EvaluatorIdentifier"
    """The ID of the evaluator to check. Must be one of the run's evaluators."""
    threshold: "capo_cloudwatchomni.types.rule_threshold.RuleThreshold"
    """The minimum score, the maximum score or the passing labels for the evaluator."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EvaluatorCriterion) -> dict:
    out: dict = {}
    out["evaluatorId"] = value["evaluator_id"]
    import capo_cloudwatchomni.types.rule_threshold

    out["threshold"] = capo_cloudwatchomni.types.rule_threshold._serialize_cbor(
        value["threshold"]
    )
    return out


def _deserialize_cbor(data: dict) -> EvaluatorCriterion:
    out: EvaluatorCriterion = {}  # type: ignore[typeddict-item]
    if data.get("evaluatorId") is not None:
        out["evaluator_id"] = data["evaluatorId"]
    else:
        out["evaluator_id"] = ""
    if data.get("threshold") is not None:
        import capo_cloudwatchomni.types.rule_threshold

        out["threshold"] = capo_cloudwatchomni.types.rule_threshold._deserialize_cbor(
            data["threshold"]
        )
    else:
        out["threshold"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: EvaluatorCriterion) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "threshold" in value:
        import capo_cloudwatchomni.types.rule_threshold

        out["threshold"] = capo_cloudwatchomni.types.rule_threshold._redact_sensitive(
            value["threshold"]
        )
    return out
