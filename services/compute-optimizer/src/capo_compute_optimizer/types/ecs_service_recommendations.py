"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_recommendation

ECSServiceRecommendations: TypeAlias = list[
    "capo_compute_optimizer.types.ecs_service_recommendation.ECSServiceRecommendation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ECSServiceRecommendations:
    import capo_compute_optimizer.types.ecs_service_recommendation

    out: ECSServiceRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_recommendation._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ECSServiceRecommendations:
    import capo_compute_optimizer.types.ecs_service_recommendation

    out: ECSServiceRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_recommendation._deserialize_cbor(
                item
            )
        )
    return out
