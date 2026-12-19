"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationRoutingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_routing_strategy


class AIRecommendationRoutingConfig(TypedDict, closed=True):
    routing_strategy: NotRequired[
        "capo_sagemaker.types.ai_recommendation_routing_strategy.AIRecommendationRoutingStrategy"
    ]
    """<p>The routing strategy. The service recommends <code>LEAST_OUTSTANDING_REQUESTS</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AIRecommendationRoutingConfig) -> dict:
    out: dict = {}
    if "routing_strategy" in value:
        import capo_sagemaker.types.ai_recommendation_routing_strategy

        out["RoutingStrategy"] = (
            capo_sagemaker.types.ai_recommendation_routing_strategy.serialize_aws_json_1_1(
                value["routing_strategy"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AIRecommendationRoutingConfig:
    out: AIRecommendationRoutingConfig = {}  # type: ignore[typeddict-item]
    if data.get("RoutingStrategy") is not None:
        import capo_sagemaker.types.ai_recommendation_routing_strategy

        out["routing_strategy"] = (
            capo_sagemaker.types.ai_recommendation_routing_strategy.deserialize_aws_json_1_1(
                data["RoutingStrategy"]
            )
        )
    return out
