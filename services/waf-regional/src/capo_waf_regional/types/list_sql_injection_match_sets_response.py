"""Generated from Smithy shape ``com.amazonaws.wafregional#ListSqlInjectionMatchSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.sql_injection_match_set_summaries


class ListSqlInjectionMatchSetsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <a>SqlInjectionMatchSet</a> objects than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>SqlInjectionMatchSet</code> objects, submit another <code>ListSqlInjectionMatchSets</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    sql_injection_match_sets: NotRequired[
        "capo_waf_regional.types.sql_injection_match_set_summaries.SqlInjectionMatchSetSummaries"
    ]
    """<p>An array of <a>SqlInjectionMatchSetSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSqlInjectionMatchSetsResponse:
    out: ListSqlInjectionMatchSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("SqlInjectionMatchSets") is not None:
        import capo_waf_regional.types.sql_injection_match_set_summaries

        out["sql_injection_match_sets"] = (
            capo_waf_regional.types.sql_injection_match_set_summaries._deserialize_aws_json_1_1(
                data["SqlInjectionMatchSets"]
            )
        )
    return out
