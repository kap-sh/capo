"""Generated from Smithy shape ``com.amazonaws.lightsail#LoadBalancerTlsPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.load_balancer_tls_policy

LoadBalancerTlsPolicyList: TypeAlias = list[
    "capo_lightsail.types.load_balancer_tls_policy.LoadBalancerTlsPolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LoadBalancerTlsPolicyList:
    import capo_lightsail.types.load_balancer_tls_policy

    out: LoadBalancerTlsPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.load_balancer_tls_policy._deserialize_aws_json_1_1(
                item
            )
        )
    return out
