"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#SetLoadBalancerPoliciesOfListenerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.access_point_port
    import capo_elastic_load_balancing.types.policy_names


class SetLoadBalancerPoliciesOfListenerInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    load_balancer_port: (
        "capo_elastic_load_balancing.types.access_point_port.AccessPointPort"
    )
    """<p>The external port of the load balancer.</p>"""
    policy_names: "capo_elastic_load_balancing.types.policy_names.PolicyNames"
    """<p>The names of the policies. This list must include all policies to be enabled. If you omit a policy that is currently enabled, it is disabled. If the list is empty, all current policies are disabled.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetLoadBalancerPoliciesOfListenerInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    pairs.append((f"{key_prefix}LoadBalancerPort", str(value["load_balancer_port"])))
    import capo_elastic_load_balancing.types.policy_names

    capo_elastic_load_balancing.types.policy_names._serialize_query(
        value["policy_names"], pairs, f"{key_prefix}PolicyNames"
    )
