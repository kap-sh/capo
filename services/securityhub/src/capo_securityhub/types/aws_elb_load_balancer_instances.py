"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbLoadBalancerInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elb_load_balancer_instance

AwsElbLoadBalancerInstances: TypeAlias = list[
    "capo_securityhub.types.aws_elb_load_balancer_instance.AwsElbLoadBalancerInstance"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbLoadBalancerInstances) -> list:
    import capo_securityhub.types.aws_elb_load_balancer_instance

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_elb_load_balancer_instance._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsElbLoadBalancerInstances:
    import capo_securityhub.types.aws_elb_load_balancer_instance

    out: AwsElbLoadBalancerInstances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_elb_load_balancer_instance._deserialize_json(
                item
            )
        )
    return out
