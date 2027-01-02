"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#AutoScalingGroupRecommendationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.auto_scaling_group_recommendation_option

AutoScalingGroupRecommendationOptions: TypeAlias = list[
    "capo_compute_optimizer.types.auto_scaling_group_recommendation_option.AutoScalingGroupRecommendationOption"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutoScalingGroupRecommendationOptions:
    import capo_compute_optimizer.types.auto_scaling_group_recommendation_option

    out: AutoScalingGroupRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.auto_scaling_group_recommendation_option._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AutoScalingGroupRecommendationOptions:
    import capo_compute_optimizer.types.auto_scaling_group_recommendation_option

    out: AutoScalingGroupRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.auto_scaling_group_recommendation_option._deserialize_cbor(
                item
            )
        )
    return out
