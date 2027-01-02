"""Generated from Smithy shape ``com.amazonaws.wafregional#ListActivatedRulesInRuleGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.activated_rules
    import capo_waf_regional.types.next_marker


class ListActivatedRulesInRuleGroupResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>ActivatedRules</code> than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>ActivatedRules</code>, submit another <code>ListActivatedRulesInRuleGroup</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    activated_rules: NotRequired[
        "capo_waf_regional.types.activated_rules.ActivatedRules"
    ]
    """<p>An array of <code>ActivatedRules</code> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListActivatedRulesInRuleGroupResponse:
    out: ListActivatedRulesInRuleGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("ActivatedRules") is not None:
        import capo_waf_regional.types.activated_rules

        out["activated_rules"] = (
            capo_waf_regional.types.activated_rules._deserialize_aws_json_1_1(
                data["ActivatedRules"]
            )
        )
    return out
