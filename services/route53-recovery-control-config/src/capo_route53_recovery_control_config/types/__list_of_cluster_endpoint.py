"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#__listOfClusterEndpoint``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.cluster_endpoint

__listOfClusterEndpoint: TypeAlias = list[
    "capo_route53_recovery_control_config.types.cluster_endpoint.ClusterEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfClusterEndpoint:
    import capo_route53_recovery_control_config.types.cluster_endpoint

    out: __listOfClusterEndpoint = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_control_config.types.cluster_endpoint._deserialize_json(
                item
            )
        )
    return out
