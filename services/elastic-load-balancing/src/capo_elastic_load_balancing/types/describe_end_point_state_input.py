"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeEndPointStateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.instances


class DescribeEndPointStateInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    instances: NotRequired["capo_elastic_load_balancing.types.instances.Instances"]
    """<p>The IDs of the instances.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeEndPointStateInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    if "instances" in value:
        import capo_elastic_load_balancing.types.instances

        capo_elastic_load_balancing.types.instances._serialize_query(
            value["instances"], pairs, f"{key_prefix}Instances"
        )
