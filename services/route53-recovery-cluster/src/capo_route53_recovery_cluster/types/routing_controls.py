"""Generated from Smithy shape ``com.amazonaws.route53recoverycluster#RoutingControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53_recovery_cluster.types.routing_control

RoutingControls: TypeAlias = list[
    "capo_route53_recovery_cluster.types.routing_control.RoutingControl"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RoutingControls:
    import capo_route53_recovery_cluster.types.routing_control

    out: RoutingControls = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53_recovery_cluster.types.routing_control._deserialize_aws_json_1_0(
                item
            )
        )
    return out
