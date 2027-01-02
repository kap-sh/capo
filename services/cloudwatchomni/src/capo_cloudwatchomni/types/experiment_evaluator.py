"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentEvaluator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_identifier
    import capo_cloudwatchomni.types.rating_scale
    import capo_cloudwatchomni.types.score_direction


class ExperimentEvaluator(TypedDict, closed=True):
    evaluator_id: "capo_cloudwatchomni.types.evaluator_identifier.EvaluatorIdentifier"
    """The ID of the evaluator, unique among the run's evaluators. The run's rule and case results refer to the evaluator by this ID."""
    rating_scale: NotRequired["capo_cloudwatchomni.types.rating_scale.RatingScale"]
    """The kind of result the evaluator produces. Must be NUMERIC when the run's rule has an evaluatorAverage gate on this evaluator. When set, a case criterion's threshold must match it: minScore or maxScore for NUMERIC, passLabels for CATEGORICAL."""
    score_direction: NotRequired[
        "capo_cloudwatchomni.types.score_direction.ScoreDirection"
    ]
    """Whether a higher or a lower score is better for the evaluator. The default is HIGHER_IS_BETTER. A case criterion and an evaluatorAverage gate on this evaluator must follow it: minScore and min for HIGHER_IS_BETTER, maxScore and max for LOWER_IS_BETTER. When the run is compared with a control, a score that moves the other way counts as a regression. Not valid when ratingScale is CATEGORICAL."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentEvaluator) -> dict:
    out: dict = {}
    out["evaluatorId"] = value["evaluator_id"]
    if "rating_scale" in value:
        import capo_cloudwatchomni.types.rating_scale

        out["ratingScale"] = capo_cloudwatchomni.types.rating_scale._serialize_cbor(
            value["rating_scale"]
        )
    if "score_direction" in value:
        import capo_cloudwatchomni.types.score_direction

        out["scoreDirection"] = (
            capo_cloudwatchomni.types.score_direction._serialize_cbor(
                value["score_direction"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> ExperimentEvaluator:
    out: ExperimentEvaluator = {}  # type: ignore[typeddict-item]
    if data.get("evaluatorId") is not None:
        out["evaluator_id"] = data["evaluatorId"]
    else:
        out["evaluator_id"] = ""
    if data.get("ratingScale") is not None:
        import capo_cloudwatchomni.types.rating_scale

        out["rating_scale"] = capo_cloudwatchomni.types.rating_scale._deserialize_cbor(
            data["ratingScale"]
        )
    if data.get("scoreDirection") is not None:
        import capo_cloudwatchomni.types.score_direction

        out["score_direction"] = (
            capo_cloudwatchomni.types.score_direction._deserialize_cbor(
                data["scoreDirection"]
            )
        )
    return out
