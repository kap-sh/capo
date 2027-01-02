"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTargetGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.marker
    import capo_elastic_load_balancing_v2.types.target_groups


class DescribeTargetGroupsOutput(TypedDict, closed=True):
    target_groups: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_groups.TargetGroups"
    ]
    """<p>Information about the target groups.</p>"""
    next_marker: NotRequired["capo_elastic_load_balancing_v2.types.marker.Marker"]
    """<p>If there are additional results, this is the marker for the next set of results. Otherwise, this is null.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeTargetGroupsOutput:
    out: DescribeTargetGroupsOutput = {}  # type: ignore[typeddict-item]
    child_target_groups = el.find("TargetGroups")
    if child_target_groups is not None:
        import capo_elastic_load_balancing_v2.types.target_groups

        out["target_groups"] = (
            capo_elastic_load_balancing_v2.types.target_groups._deserialize_query(
                child_target_groups
            )
        )
    child_next_marker = el.find("NextMarker")
    if child_next_marker is not None:
        out["next_marker"] = str(child_next_marker.text or "")
    return out
