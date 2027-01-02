"""Generated from Smithy shape ``com.amazonaws.wafregional#ListWebACLsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.next_marker
    import capo_waf_regional.types.web_acl_summaries


class ListWebACLsResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>If you have more <code>WebACL</code> objects than the number that you specified for <code>Limit</code> in the request, the response includes a <code>NextMarker</code> value. To list more <code>WebACL</code> objects, submit another <code>ListWebACLs</code> request, and specify the <code>NextMarker</code> value from the response in the <code>NextMarker</code> value in the next request.</p>"""
    web_ac_ls: NotRequired["capo_waf_regional.types.web_acl_summaries.WebACLSummaries"]
    """<p>An array of <a>WebACLSummary</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWebACLsResponse:
    out: ListWebACLsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("WebACLs") is not None:
        import capo_waf_regional.types.web_acl_summaries

        out["web_ac_ls"] = (
            capo_waf_regional.types.web_acl_summaries._deserialize_aws_json_1_1(
                data["WebACLs"]
            )
        )
    return out
