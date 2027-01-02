"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#__listOfCluster``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.cluster

__listOfCluster: TypeAlias = list[
    "capo_route53_recovery_control_config.types.cluster.Cluster"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfCluster:
    import capo_route53_recovery_control_config.types.cluster

    out: __listOfCluster = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_control_config.types.cluster._deserialize_json(item)
        )
    return out
