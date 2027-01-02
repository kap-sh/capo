"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DeleteLoadBalancerListenerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.ports


class DeleteLoadBalancerListenerInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    load_balancer_ports: "capo_elastic_load_balancing.types.ports.Ports"
    """<p>The client port numbers of the listeners.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteLoadBalancerListenerInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    import capo_elastic_load_balancing.types.ports

    capo_elastic_load_balancing.types.ports._serialize_query(
        value["load_balancer_ports"], pairs, f"{key_prefix}LoadBalancerPorts"
    )
