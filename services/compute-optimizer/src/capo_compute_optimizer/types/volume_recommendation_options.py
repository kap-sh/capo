"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#VolumeRecommendationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.volume_recommendation_option

VolumeRecommendationOptions: TypeAlias = list[
    "capo_compute_optimizer.types.volume_recommendation_option.VolumeRecommendationOption"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> VolumeRecommendationOptions:
    import capo_compute_optimizer.types.volume_recommendation_option

    out: VolumeRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.volume_recommendation_option._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> VolumeRecommendationOptions:
    import capo_compute_optimizer.types.volume_recommendation_option

    out: VolumeRecommendationOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.volume_recommendation_option._deserialize_cbor(
                item
            )
        )
    return out
