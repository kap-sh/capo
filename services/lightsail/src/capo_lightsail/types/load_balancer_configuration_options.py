"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerConfigurationOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_attribute_name
    import capo_lightsail.types.string

LoadBalancerConfigurationOptions: TypeAlias = dict[
    "capo_lightsail.types.load_balancer_attribute_name.LoadBalancerAttributeName",
    "capo_lightsail.types.string.string",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LoadBalancerConfigurationOptions:
    out: LoadBalancerConfigurationOptions = {}
    for key, value in data.items():
        import capo_lightsail.types.load_balancer_attribute_name

        if value is None:
            continue
        out[
            capo_lightsail.types.load_balancer_attribute_name._deserialize_aws_json_1_1(
                key
            )
        ] = value
    return out
