"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateLoadBalancerListenerInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.listeners


class CreateLoadBalancerListenerInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    listeners: "capo_elastic_load_balancing.types.listeners.Listeners"
    """<p>The listeners.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateLoadBalancerListenerInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    import capo_elastic_load_balancing.types.listeners

    capo_elastic_load_balancing.types.listeners._serialize_query(
        value["listeners"], pairs, f"{key_prefix}Listeners"
    )
