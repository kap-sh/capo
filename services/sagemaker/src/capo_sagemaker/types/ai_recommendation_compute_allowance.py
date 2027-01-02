"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationComputeAllowance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_node_limit_list


class AIRecommendationComputeAllowance(TypedDict, closed=True):
    node_limits: NotRequired[
        "capo_sagemaker.types.ai_recommendation_node_limit_list.AIRecommendationNodeLimitList"
    ]
    """<p>The instance type of the nodes that the job adds to the cluster for its benchmarks, and the maximum number of them it can use at one time. Specify one entry. The limit is a maximum, not a reservation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationComputeAllowance) -> dict:
    out: dict = {}
    if "node_limits" in value:
        import capo_sagemaker.types.ai_recommendation_node_limit_list

        out["NodeLimits"] = (
            capo_sagemaker.types.ai_recommendation_node_limit_list._serialize_aws_json_1_1(
                value["node_limits"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationComputeAllowance:
    out: AIRecommendationComputeAllowance = {}  # type: ignore[typeddict-item]
    if data.get("NodeLimits") is not None:
        import capo_sagemaker.types.ai_recommendation_node_limit_list

        out["node_limits"] = (
            capo_sagemaker.types.ai_recommendation_node_limit_list._deserialize_aws_json_1_1(
                data["NodeLimits"]
            )
        )
    return out
