"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceRecommendationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_recommendation_option

ECSServiceRecommendationOptions: TypeAlias = list[
    "capo_compute_optimizer.types.ecs_service_recommendation_option.ECSServiceRecommendationOption"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ECSServiceRecommendationOptions:
    import capo_compute_optimizer.types.ecs_service_recommendation_option

    out: ECSServiceRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_recommendation_option._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ECSServiceRecommendationOptions:
    import capo_compute_optimizer.types.ecs_service_recommendation_option

    out: ECSServiceRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_recommendation_option._deserialize_cbor(
                item
            )
        )
    return out
