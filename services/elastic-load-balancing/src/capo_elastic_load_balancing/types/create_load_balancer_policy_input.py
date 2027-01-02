"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateLoadBalancerPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.policy_attributes
    import capo_elastic_load_balancing.types.policy_name
    import capo_elastic_load_balancing.types.policy_type_name


class CreateLoadBalancerPolicyInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    policy_name: "capo_elastic_load_balancing.types.policy_name.PolicyName"
    """<p>The name of the load balancer policy to be created. This name must be unique within the set of policies for this load balancer.</p>"""
    policy_type_name: (
        "capo_elastic_load_balancing.types.policy_type_name.PolicyTypeName"
    )
    """<p>The name of the base policy type. To get the list of policy types, use <a>DescribeLoadBalancerPolicyTypes</a>.</p>"""
    policy_attributes: NotRequired[
        "capo_elastic_load_balancing.types.policy_attributes.PolicyAttributes"
    ]
    """<p>The policy attributes.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateLoadBalancerPolicyInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    pairs.append((f"{key_prefix}PolicyName", str(value["policy_name"])))
    pairs.append((f"{key_prefix}PolicyTypeName", str(value["policy_type_name"])))
    if "policy_attributes" in value:
        import capo_elastic_load_balancing.types.policy_attributes

        capo_elastic_load_balancing.types.policy_attributes._serialize_query(
            value["policy_attributes"], pairs, f"{key_prefix}PolicyAttributes"
        )
