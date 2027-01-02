"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeAccessPointsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.load_balancer_names
    import capo_elastic_load_balancing.types.marker
    import capo_elastic_load_balancing.types.page_size


class DescribeAccessPointsInput(TypedDict, closed=True):
    load_balancer_names: NotRequired[
        "capo_elastic_load_balancing.types.load_balancer_names.LoadBalancerNames"
    ]
    """<p>The names of the load balancers.</p>"""
    marker: NotRequired["capo_elastic_load_balancing.types.marker.Marker"]
    """<p>The marker for the next set of results. (You received this marker from a previous call.)</p>"""
    page_size: NotRequired["capo_elastic_load_balancing.types.page_size.PageSize"]
    """<p>The maximum number of results to return with this call (a number from 1 to 400). The default is 400.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeAccessPointsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "load_balancer_names" in value:
        import capo_elastic_load_balancing.types.load_balancer_names

        capo_elastic_load_balancing.types.load_balancer_names._serialize_query(
            value["load_balancer_names"], pairs, f"{key_prefix}LoadBalancerNames"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "page_size" in value:
        pairs.append((f"{key_prefix}PageSize", str(value["page_size"])))
