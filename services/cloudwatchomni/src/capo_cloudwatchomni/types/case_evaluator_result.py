"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseEvaluatorResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_text
    import capo_cloudwatchomni.types.evaluator_identifier
    import capo_cloudwatchomni.types.evaluator_label
    import capo_cloudwatchomni.types.scoring_error


class CaseEvaluatorResult(TypedDict, closed=True):
    evaluator_id: "capo_cloudwatchomni.types.evaluator_identifier.EvaluatorIdentifier"
    """The ID of the evaluator that produced this result. Must be one of the run's evaluators."""
    score: NotRequired["float"]
    """The numeric score, a finite number from -1e9 to 1e9. The service keeps up to 12 decimal places."""
    label: NotRequired["capo_cloudwatchomni.types.evaluator_label.EvaluatorLabel"]
    """The categorical label the evaluator assigned to the case."""
    explanation: NotRequired["capo_cloudwatchomni.types.case_text.CaseText"]
    """The evaluator's explanation of the result. Truncated above 4 KB, in which case explanationTruncated is true."""
    explanation_truncated: NotRequired["bool"]
    """Whether explanation was truncated."""
    error: NotRequired["capo_cloudwatchomni.types.scoring_error.ScoringError"]
    """The error, when the evaluator produced no result for the case. Cannot be set together with score or label."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseEvaluatorResult) -> dict:
    out: dict = {}
    out["evaluatorId"] = value["evaluator_id"]
    if "score" in value:
        out["score"] = value["score"]
    if "label" in value:
        out["label"] = value["label"]
    if "explanation" in value:
        out["explanation"] = value["explanation"]
    if "explanation_truncated" in value:
        out["explanationTruncated"] = value["explanation_truncated"]
    if "error" in value:
        import capo_cloudwatchomni.types.scoring_error

        out["error"] = capo_cloudwatchomni.types.scoring_error.serialize_cbor(
            value["error"]
        )
    return out


def deserialize_cbor(data: dict) -> CaseEvaluatorResult:
    out: CaseEvaluatorResult = {}  # type: ignore[typeddict-item]
    if data.get("evaluatorId") is not None:
        out["evaluator_id"] = data["evaluatorId"]
    else:
        out["evaluator_id"] = ""
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    if data.get("label") is not None:
        out["label"] = data["label"]
    if data.get("explanation") is not None:
        out["explanation"] = data["explanation"]
    if data.get("explanationTruncated") is not None:
        out["explanation_truncated"] = data["explanationTruncated"]
    if data.get("error") is not None:
        import capo_cloudwatchomni.types.scoring_error

        out["error"] = capo_cloudwatchomni.types.scoring_error.deserialize_cbor(
            data["error"]
        )
    return out


def redact_sensitive(value: CaseEvaluatorResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "label" in value:
        out["label"] = "*** Sensitive Data Redacted ***"
    if "explanation" in value:
        out["explanation"] = "*** Sensitive Data Redacted ***"
    return out
