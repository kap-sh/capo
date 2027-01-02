"""Generated from Smithy shape ``com.amazonaws.wafregional#ListRegexMatchSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.regex_match_set_summaries


class ListRegexMatchSetsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>RegexMatchSet</code> objects than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>RegexMatchSet</code> objects, submit another <code>ListRegexMatchSets</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    regex_match_sets: NotRequired[
        "capo_waf_regional.types.regex_match_set_summaries.RegexMatchSetSummaries"
    ]
    """<p>An array of <a>RegexMatchSetSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRegexMatchSetsResponse:
    out: ListRegexMatchSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("RegexMatchSets") is not None:
        import capo_waf_regional.types.regex_match_set_summaries

        out["regex_match_sets"] = (
            capo_waf_regional.types.regex_match_set_summaries._deserialize_aws_json_1_1(
                data["RegexMatchSets"]
            )
        )
    return out
