"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceRecommendationFindingReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_code

ECSServiceRecommendationFindingReasonCodes: TypeAlias = list[
    "capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_code.ECSServiceRecommendationFindingReasonCode"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ECSServiceRecommendationFindingReasonCodes:
    import capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_code

    out: ECSServiceRecommendationFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_code._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ECSServiceRecommendationFindingReasonCodes:
    import capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_code

    out: ECSServiceRecommendationFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.ecs_service_recommendation_finding_reason_code._deserialize_cbor(
                item
            )
        )
    return out
