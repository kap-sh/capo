"""Generated from Smithy shape ``com.amazonaws.wafv2#ListRuleGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.next_marker
    import capo_wafv2.types.rule_group_summaries


class ListRuleGroupsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_wafv2.types.next_marker.NextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""
    rule_groups: NotRequired["capo_wafv2.types.rule_group_summaries.RuleGroupSummaries"]
    """<p>Array of rule groups. If you specified a <code>Limit</code> in your request, this might not be the full list. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRuleGroupsResponse:
    out: ListRuleGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("RuleGroups") is not None:
        import capo_wafv2.types.rule_group_summaries

        out["rule_groups"] = (
            capo_wafv2.types.rule_group_summaries._deserialize_aws_json_1_1(
                data["RuleGroups"]
            )
        )
    return out
