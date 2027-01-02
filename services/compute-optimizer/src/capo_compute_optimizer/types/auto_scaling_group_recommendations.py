"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#AutoScalingGroupRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.auto_scaling_group_recommendation

AutoScalingGroupRecommendations: TypeAlias = list[
    "capo_compute_optimizer.types.auto_scaling_group_recommendation.AutoScalingGroupRecommendation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutoScalingGroupRecommendations:
    import capo_compute_optimizer.types.auto_scaling_group_recommendation

    out: AutoScalingGroupRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.auto_scaling_group_recommendation._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AutoScalingGroupRecommendations:
    import capo_compute_optimizer.types.auto_scaling_group_recommendation

    out: AutoScalingGroupRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.auto_scaling_group_recommendation._deserialize_cbor(
                item
            )
        )
    return out
