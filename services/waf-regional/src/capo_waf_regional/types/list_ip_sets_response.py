"""Generated from Smithy shape ``com.amazonaws.wafregional#ListIPSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.ip_set_summaries
    import capo_waf_regional.types.next_marker


class ListIPSetsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>To list more <code>IPSet</code> objects, submit another <code>ListIPSets</code> request, and in the next request use the <code>NextMarker</code> response value as the <code>NextMarker</code> value.</p>"""
    ip_sets: NotRequired["capo_waf_regional.types.ip_set_summaries.IPSetSummaries"]
    """<p>An array of <a>IPSetSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListIPSetsResponse:
    out: ListIPSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("IPSets") is not None:
        import capo_waf_regional.types.ip_set_summaries

        out["ip_sets"] = (
            capo_waf_regional.types.ip_set_summaries._deserialize_aws_json_1_1(
                data["IPSets"]
            )
        )
    return out
