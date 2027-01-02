"""Generated from Smithy shape ``com.amazonaws.autoscaling#AutoScalingGroupsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.auto_scaling_groups
    import capo_auto_scaling.types.xml_string


class AutoScalingGroupsType(TypedDict, closed=True):
    auto_scaling_groups: NotRequired[
        "capo_auto_scaling.types.auto_scaling_groups.AutoScalingGroups"
    ]
    """<p>The groups.</p>"""
    next_token: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the <code>NextToken</code> value when requesting the next set of items. This value is null when there are no more items to return.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AutoScalingGroupsType:
    out: AutoScalingGroupsType = {}  # type: ignore[typeddict-item]
    child_auto_scaling_groups = el.find("AutoScalingGroups")
    if child_auto_scaling_groups is not None:
        import capo_auto_scaling.types.auto_scaling_groups

        out["auto_scaling_groups"] = (
            capo_auto_scaling.types.auto_scaling_groups._deserialize_query(
                child_auto_scaling_groups
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
