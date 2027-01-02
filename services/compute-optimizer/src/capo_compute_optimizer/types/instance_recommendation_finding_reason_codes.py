"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#InstanceRecommendationFindingReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.instance_recommendation_finding_reason_code

InstanceRecommendationFindingReasonCodes: TypeAlias = list[
    "capo_compute_optimizer.types.instance_recommendation_finding_reason_code.InstanceRecommendationFindingReasonCode"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InstanceRecommendationFindingReasonCodes:
    import capo_compute_optimizer.types.instance_recommendation_finding_reason_code

    out: InstanceRecommendationFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.instance_recommendation_finding_reason_code._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InstanceRecommendationFindingReasonCodes:
    import capo_compute_optimizer.types.instance_recommendation_finding_reason_code

    out: InstanceRecommendationFindingReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.instance_recommendation_finding_reason_code._deserialize_cbor(
                item
            )
        )
    return out
