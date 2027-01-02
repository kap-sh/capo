"""Generated from Smithy shape ``com.amazonaws.wafregional#ListRateBasedRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.rule_summaries


class ListRateBasedRulesResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>Rules</code> than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>Rules</code>, submit another <code>ListRateBasedRules</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    rules: NotRequired["capo_waf_regional.types.rule_summaries.RuleSummaries"]
    """<p>An array of <a>RuleSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRateBasedRulesResponse:
    out: ListRateBasedRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("Rules") is not None:
        import capo_waf_regional.types.rule_summaries

        out["rules"] = capo_waf_regional.types.rule_summaries._deserialize_aws_json_1_1(
            data["Rules"]
        )
    return out
