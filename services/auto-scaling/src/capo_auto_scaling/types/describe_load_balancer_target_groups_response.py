"""Generated from Smithy shape ``com.amazonaws.autoscaling#DescribeLoadBalancerTargetGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.load_balancer_target_group_states
    import capo_auto_scaling.types.xml_string


class DescribeLoadBalancerTargetGroupsResponse(TypedDict, closed=True):
    load_balancer_target_groups: NotRequired[
        "capo_auto_scaling.types.load_balancer_target_group_states.LoadBalancerTargetGroupStates"
    ]
    """<p>Information about the target groups.</p>"""
    next_token: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the <code>NextToken</code> value when requesting the next set of items. This value is null when there are no more items to return.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeLoadBalancerTargetGroupsResponse:
    out: DescribeLoadBalancerTargetGroupsResponse = {}  # type: ignore[typeddict-item]
    child_load_balancer_target_groups = el.find("LoadBalancerTargetGroups")
    if child_load_balancer_target_groups is not None:
        import capo_auto_scaling.types.load_balancer_target_group_states

        out["load_balancer_target_groups"] = (
            capo_auto_scaling.types.load_balancer_target_group_states._deserialize_query(
                child_load_balancer_target_groups
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
