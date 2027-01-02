"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer

LoadBalancerList: TypeAlias = list["capo_lightsail.types.load_balancer.LoadBalancer"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LoadBalancerList:
    import capo_lightsail.types.load_balancer

    out: LoadBalancerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.load_balancer._deserialize_aws_json_1_1(item))
    return out
