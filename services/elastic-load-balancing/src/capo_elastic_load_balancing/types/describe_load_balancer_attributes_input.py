"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeLoadBalancerAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name


class DescribeLoadBalancerAttributesInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeLoadBalancerAttributesInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
