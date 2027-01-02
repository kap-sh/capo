"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeSSLPoliciesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer_type_enum
    import capo_elastic_load_balancing_v2.types.marker
    import capo_elastic_load_balancing_v2.types.page_size
    import capo_elastic_load_balancing_v2.types.ssl_policy_names


class DescribeSSLPoliciesInput(TypedDict, closed=True):
    names: NotRequired[
        "capo_elastic_load_balancing_v2.types.ssl_policy_names.SslPolicyNames"
    ]
    """<p>The names of the policies.</p>"""
    marker: NotRequired["capo_elastic_load_balancing_v2.types.marker.Marker"]
    """<p>The marker for the next set of results. (You received this marker from a previous call.)</p>"""
    page_size: NotRequired["capo_elastic_load_balancing_v2.types.page_size.PageSize"]
    """<p>The maximum number of results to return with this call.</p>"""
    load_balancer_type: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_type_enum.LoadBalancerTypeEnum"
    ]
    """<p> The type of load balancer. The default lists the SSL policies for all load balancers.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeSSLPoliciesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "names" in value:
        import capo_elastic_load_balancing_v2.types.ssl_policy_names

        capo_elastic_load_balancing_v2.types.ssl_policy_names._serialize_query(
            value["names"], pairs, f"{key_prefix}Names"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "page_size" in value:
        pairs.append((f"{key_prefix}PageSize", str(value["page_size"])))
    if "load_balancer_type" in value:
        import capo_elastic_load_balancing_v2.types.load_balancer_type_enum

        capo_elastic_load_balancing_v2.types.load_balancer_type_enum._serialize_query(
            value["load_balancer_type"], pairs, f"{key_prefix}LoadBalancerType"
        )
