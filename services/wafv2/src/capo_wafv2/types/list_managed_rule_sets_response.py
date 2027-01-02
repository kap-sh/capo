"""Generated from Smithy shape ``com.amazonaws.wafv2#ListManagedRuleSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.managed_rule_set_summaries
    import capo_wafv2.types.next_marker


class ListManagedRuleSetsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_wafv2.types.next_marker.NextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""
    managed_rule_sets: NotRequired[
        "capo_wafv2.types.managed_rule_set_summaries.ManagedRuleSetSummaries"
    ]
    """<p>Your managed rule sets. If you specified a <code>Limit</code> in your request, this might not be the full list. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListManagedRuleSetsResponse:
    out: ListManagedRuleSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("ManagedRuleSets") is not None:
        import capo_wafv2.types.managed_rule_set_summaries

        out["managed_rule_sets"] = (
            capo_wafv2.types.managed_rule_set_summaries._deserialize_aws_json_1_1(
                data["ManagedRuleSets"]
            )
        )
    return out
