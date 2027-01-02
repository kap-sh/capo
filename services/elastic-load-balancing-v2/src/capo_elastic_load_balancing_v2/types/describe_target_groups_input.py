"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTargetGroupsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer_arn
    import capo_elastic_load_balancing_v2.types.marker
    import capo_elastic_load_balancing_v2.types.page_size
    import capo_elastic_load_balancing_v2.types.target_group_arns
    import capo_elastic_load_balancing_v2.types.target_group_names


class DescribeTargetGroupsInput(TypedDict, closed=True):
    load_balancer_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_arn.LoadBalancerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the load balancer.</p>"""
    target_group_arns: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_group_arns.TargetGroupArns"
    ]
    """<p>The Amazon Resource Names (ARN) of the target groups.</p>"""
    names: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_group_names.TargetGroupNames"
    ]
    """<p>The names of the target groups.</p>"""
    marker: NotRequired["capo_elastic_load_balancing_v2.types.marker.Marker"]
    """<p>The marker for the next set of results. (You received this marker from a previous call.)</p>"""
    page_size: NotRequired["capo_elastic_load_balancing_v2.types.page_size.PageSize"]
    """<p>The maximum number of results to return with this call.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeTargetGroupsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "load_balancer_arn" in value:
        pairs.append((f"{key_prefix}LoadBalancerArn", str(value["load_balancer_arn"])))
    if "target_group_arns" in value:
        import capo_elastic_load_balancing_v2.types.target_group_arns

        capo_elastic_load_balancing_v2.types.target_group_arns._serialize_query(
            value["target_group_arns"], pairs, f"{key_prefix}TargetGroupArns"
        )
    if "names" in value:
        import capo_elastic_load_balancing_v2.types.target_group_names

        capo_elastic_load_balancing_v2.types.target_group_names._serialize_query(
            value["names"], pairs, f"{key_prefix}Names"
        )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "page_size" in value:
        pairs.append((f"{key_prefix}PageSize", str(value["page_size"])))
