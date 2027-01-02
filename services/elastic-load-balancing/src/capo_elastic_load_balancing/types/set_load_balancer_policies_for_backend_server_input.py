"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#SetLoadBalancerPoliciesForBackendServerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.end_point_port
    import capo_elastic_load_balancing.types.policy_names


class SetLoadBalancerPoliciesForBackendServerInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    instance_port: "capo_elastic_load_balancing.types.end_point_port.EndPointPort"
    """<p>The port number associated with the EC2 instance.</p>"""
    policy_names: "capo_elastic_load_balancing.types.policy_names.PolicyNames"
    """<p>The names of the policies. If the list is empty, then all current polices are removed from the EC2 instance.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetLoadBalancerPoliciesForBackendServerInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    pairs.append((f"{key_prefix}InstancePort", str(value["instance_port"])))
    import capo_elastic_load_balancing.types.policy_names

    capo_elastic_load_balancing.types.policy_names._serialize_query(
        value["policy_names"], pairs, f"{key_prefix}PolicyNames"
    )
