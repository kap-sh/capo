"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationPerformanceTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_constraint_list


class AIRecommendationPerformanceTarget(TypedDict, closed=True):
    constraints: NotRequired[
        "capo_sagemaker.types.ai_recommendation_constraint_list.AIRecommendationConstraintList"
    ]
    """<p>An array with one performance constraint: the metric recommendations are ranked by or, where numeric performance targets are enabled, a <code>Target</code> they must meet. A job with a numeric performance target can use up to 3 instance types, including the instance types from your capacity reservations. With <code>AdapterSource</code>, a <code>Target</code> on <code>ttft-ms</code>, <code>throughput</code>, or <code>cost</code> isn't applied, and a <code>Target</code> on any other metric is rejected.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationPerformanceTarget) -> dict:
    out: dict = {}
    if "constraints" in value:
        import capo_sagemaker.types.ai_recommendation_constraint_list

        out["Constraints"] = (
            capo_sagemaker.types.ai_recommendation_constraint_list._serialize_aws_json_1_1(
                value["constraints"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationPerformanceTarget:
    out: AIRecommendationPerformanceTarget = {}  # type: ignore[typeddict-item]
    if data.get("Constraints") is not None:
        import capo_sagemaker.types.ai_recommendation_constraint_list

        out["constraints"] = (
            capo_sagemaker.types.ai_recommendation_constraint_list._deserialize_aws_json_1_1(
                data["Constraints"]
            )
        )
    return out
