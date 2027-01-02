"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ContainerRecommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.container_recommendation

ContainerRecommendations: TypeAlias = list[
    "capo_compute_optimizer.types.container_recommendation.ContainerRecommendation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ContainerRecommendations:
    import capo_compute_optimizer.types.container_recommendation

    out: ContainerRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.container_recommendation._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContainerRecommendations:
    import capo_compute_optimizer.types.container_recommendation

    out: ContainerRecommendations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.container_recommendation._deserialize_cbor(
                item
            )
        )
    return out
