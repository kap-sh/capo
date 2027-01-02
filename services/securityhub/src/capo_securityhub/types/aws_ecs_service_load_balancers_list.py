"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsServiceLoadBalancersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_service_load_balancers_details

AwsEcsServiceLoadBalancersList: TypeAlias = list[
    "capo_securityhub.types.aws_ecs_service_load_balancers_details.AwsEcsServiceLoadBalancersDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsServiceLoadBalancersList) -> list:
    import capo_securityhub.types.aws_ecs_service_load_balancers_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ecs_service_load_balancers_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEcsServiceLoadBalancersList:
    import capo_securityhub.types.aws_ecs_service_load_balancers_details

    out: AwsEcsServiceLoadBalancersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ecs_service_load_balancers_details._deserialize_json(
                item
            )
        )
    return out
