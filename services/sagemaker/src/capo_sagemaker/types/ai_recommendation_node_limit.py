"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationNodeLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_node_count
    import capo_sagemaker.types.ai_recommendation_node_selector


class AIRecommendationNodeLimit(TypedDict, closed=True):
    selector: NotRequired[
        "capo_sagemaker.types.ai_recommendation_node_selector.AIRecommendationNodeSelector"
    ]
    """<p>The cluster nodes that the limit applies to.</p>"""
    max_nodes: NotRequired[
        "capo_sagemaker.types.ai_recommendation_node_count.AIRecommendationNodeCount"
    ]
    """<p>The maximum number of nodes that the job can use at one time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AIRecommendationNodeLimit) -> dict:
    out: dict = {}
    if "selector" in value:
        import capo_sagemaker.types.ai_recommendation_node_selector

        out["Selector"] = (
            capo_sagemaker.types.ai_recommendation_node_selector._serialize_aws_json_1_1(
                value["selector"]
            )
        )
    if "max_nodes" in value:
        out["MaxNodes"] = value["max_nodes"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationNodeLimit:
    out: AIRecommendationNodeLimit = {}  # type: ignore[typeddict-item]
    if data.get("Selector") is not None:
        import capo_sagemaker.types.ai_recommendation_node_selector

        out["selector"] = (
            capo_sagemaker.types.ai_recommendation_node_selector._deserialize_aws_json_1_1(
                data["Selector"]
            )
        )
    if data.get("MaxNodes") is not None:
        out["max_nodes"] = data["MaxNodes"]
    return out
