"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTrafficMirrorFilterRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.traffic_mirror_filter_rule_set


class DescribeTrafficMirrorFilterRulesResult(TypedDict, closed=True):
    traffic_mirror_filter_rules: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_rule_set.TrafficMirrorFilterRuleSet"
    ]
    """<p>Traffic mirror rules.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. The value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeTrafficMirrorFilterRulesResult:
    out: DescribeTrafficMirrorFilterRulesResult = {}  # type: ignore[typeddict-item]
    child_traffic_mirror_filter_rules = el.find("trafficMirrorFilterRuleSet")
    if child_traffic_mirror_filter_rules is not None:
        import capo_ec2.types.traffic_mirror_filter_rule_set

        out["traffic_mirror_filter_rules"] = (
            capo_ec2.types.traffic_mirror_filter_rule_set._deserialize_ec2_query(
                child_traffic_mirror_filter_rules
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
