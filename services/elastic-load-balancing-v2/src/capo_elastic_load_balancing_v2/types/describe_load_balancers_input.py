"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeLoadBalancersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer_arns
    import capo_elastic_load_balancing_v2.types.load_balancer_names
    import capo_elastic_load_balancing_v2.types.marker
    import capo_elastic_load_balancing_v2.types.page_size


class DescribeLoadBalancersInput(TypedDict, closed=True):
    load_balancer_arns: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_arns.LoadBalancerArns"
    ]
    """<p>The Amazon Resource Names (ARN) of the load balancers. You can specify up to 20 load balancers in a single call.</p>"""
    names: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_names.LoadBalancerNames"
    ]
    """<p>The names of the load balancers.</p>"""
    marker: NotRequired["capo_elastic_load_balancing_v2.types.marker.Marker"]
    """<p>The marker for the next set of results. (You received this marker from a previous call.)</p>"""
    page_size: NotRequired["capo_elastic_load_balancing_v2.types.page_size.PageSize"]
    """<p>The maximum number of results to return with this call.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeLoadBalancersInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "load_balancer_arns" in value:
        import capo_elastic_load_balancing_v2.types.load_balancer_arns

        capo_elastic_load_balancing_v2.types.load_balancer_arns._serialize_query(
            value["load_balancer_arns"], pairs, f"{key_prefix}LoadBalancerArns"
        )
    if "names" in value:
        import capo_elastic_load_balancing_v2.types.load_balancer_names

        capo_elastic_load_balancing_v2.types.load_balancer_names._serialize_query(
            value["names"], pairs, f"{key_prefix}Names"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "page_size" in value:
        pairs.append((f"{key_prefix}PageSize", str(value["page_size"])))
