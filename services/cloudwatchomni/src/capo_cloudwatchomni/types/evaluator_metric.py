"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvaluatorMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_identifier
    import capo_cloudwatchomni.types.label_count_map


class EvaluatorMetric(TypedDict, closed=True):
    evaluator_id: "capo_cloudwatchomni.types.evaluator_identifier.EvaluatorIdentifier"
    """The ID of the evaluator."""
    average: NotRequired["float"]
    """The average score across the scored cases, for a numeric evaluator."""
    min: NotRequired["float"]
    """The lowest score across the scored cases, for a numeric evaluator."""
    max: NotRequired["float"]
    """The highest score across the scored cases, for a numeric evaluator."""
    label_counts: NotRequired["capo_cloudwatchomni.types.label_count_map.LabelCountMap"]
    """The number of cases with each label, for a categorical evaluator."""
    scored_count: NotRequired["int"]
    """The number of cases the evaluator scored."""
    passed_count: NotRequired["int"]
    """The number of cases that met the rule's criterion for this evaluator. Runs with a rule only."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvaluatorMetric) -> dict:
    out: dict = {}
    out["evaluatorId"] = value["evaluator_id"]
    if "average" in value:
        out["average"] = value["average"]
    if "min" in value:
        out["min"] = value["min"]
    if "max" in value:
        out["max"] = value["max"]
    if "label_counts" in value:
        import capo_cloudwatchomni.types.label_count_map

        out["labelCounts"] = capo_cloudwatchomni.types.label_count_map.serialize_cbor(
            value["label_counts"]
        )
    if "scored_count" in value:
        out["scoredCount"] = value["scored_count"]
    if "passed_count" in value:
        out["passedCount"] = value["passed_count"]
    return out


def deserialize_cbor(data: dict) -> EvaluatorMetric:
    out: EvaluatorMetric = {}  # type: ignore[typeddict-item]
    if data.get("evaluatorId") is not None:
        out["evaluator_id"] = data["evaluatorId"]
    else:
        out["evaluator_id"] = ""
    if data.get("average") is not None:
        out["average"] = float(data["average"])
    if data.get("min") is not None:
        out["min"] = float(data["min"])
    if data.get("max") is not None:
        out["max"] = float(data["max"])
    if data.get("labelCounts") is not None:
        import capo_cloudwatchomni.types.label_count_map

        out["label_counts"] = (
            capo_cloudwatchomni.types.label_count_map.deserialize_cbor(
                data["labelCounts"]
            )
        )
    if data.get("scoredCount") is not None:
        out["scored_count"] = data["scoredCount"]
    if data.get("passedCount") is not None:
        out["passed_count"] = data["passedCount"]
    return out
