"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbv2LoadBalancerAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elbv2_load_balancer_attribute

AwsElbv2LoadBalancerAttributes: TypeAlias = list[
    "capo_securityhub.types.aws_elbv2_load_balancer_attribute.AwsElbv2LoadBalancerAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbv2LoadBalancerAttributes) -> list:
    import capo_securityhub.types.aws_elbv2_load_balancer_attribute

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_elbv2_load_balancer_attribute._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsElbv2LoadBalancerAttributes:
    import capo_securityhub.types.aws_elbv2_load_balancer_attribute

    out: AwsElbv2LoadBalancerAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_elbv2_load_balancer_attribute._deserialize_json(
                item
            )
        )
    return out
