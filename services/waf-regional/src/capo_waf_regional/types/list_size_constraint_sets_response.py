"""Generated from Smithy shape ``com.amazonaws.wafregional#ListSizeConstraintSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.size_constraint_set_summaries


class ListSizeConstraintSetsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>SizeConstraintSet</code> objects than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>SizeConstraintSet</code> objects, submit another <code>ListSizeConstraintSets</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    size_constraint_sets: NotRequired[
        "capo_waf_regional.types.size_constraint_set_summaries.SizeConstraintSetSummaries"
    ]
    """<p>An array of <a>SizeConstraintSetSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSizeConstraintSetsResponse:
    out: ListSizeConstraintSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("SizeConstraintSets") is not None:
        import capo_waf_regional.types.size_constraint_set_summaries

        out["size_constraint_sets"] = (
            capo_waf_regional.types.size_constraint_set_summaries._deserialize_aws_json_1_1(
                data["SizeConstraintSets"]
            )
        )
    return out
