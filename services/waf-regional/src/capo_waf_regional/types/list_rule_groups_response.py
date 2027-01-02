"""Generated from Smithy shape ``com.amazonaws.wafregional#ListRuleGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.rule_group_summaries


class ListRuleGroupsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>RuleGroups</code> than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>RuleGroups</code>, submit another <code>ListRuleGroups</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    rule_groups: NotRequired[
        "capo_waf_regional.types.rule_group_summaries.RuleGroupSummaries"
    ]
    """<p>An array of <a>RuleGroup</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRuleGroupsResponse:
    out: ListRuleGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("RuleGroups") is not None:
        import capo_waf_regional.types.rule_group_summaries

        out["rule_groups"] = (
            capo_waf_regional.types.rule_group_summaries._deserialize_aws_json_1_1(
                data["RuleGroups"]
            )
        )
    return out
