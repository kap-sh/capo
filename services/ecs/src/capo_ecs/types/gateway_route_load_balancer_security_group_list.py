"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayRouteLoadBalancerSecurityGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.gateway_route_load_balancer_security_group

GatewayRouteLoadBalancerSecurityGroupList: TypeAlias = list[
    "capo_ecs.types.gateway_route_load_balancer_security_group.GatewayRouteLoadBalancerSecurityGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GatewayRouteLoadBalancerSecurityGroupList:
    import capo_ecs.types.gateway_route_load_balancer_security_group

    out: GatewayRouteLoadBalancerSecurityGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.gateway_route_load_balancer_security_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
