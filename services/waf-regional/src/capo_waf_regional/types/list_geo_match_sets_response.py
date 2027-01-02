"""Generated from Smithy shape ``com.amazonaws.wafregional#ListGeoMatchSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.geo_match_set_summaries
    import capo_waf_regional.types.next_marker


class ListGeoMatchSetsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>GeoMatchSet</code> objects than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>GeoMatchSet</code> objects, submit another <code>ListGeoMatchSets</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    geo_match_sets: NotRequired[
        "capo_waf_regional.types.geo_match_set_summaries.GeoMatchSetSummaries"
    ]
    """<p>An array of <a>GeoMatchSetSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGeoMatchSetsResponse:
    out: ListGeoMatchSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("GeoMatchSets") is not None:
        import capo_waf_regional.types.geo_match_set_summaries

        out["geo_match_sets"] = (
            capo_waf_regional.types.geo_match_set_summaries._deserialize_aws_json_1_1(
                data["GeoMatchSets"]
            )
        )
    return out
